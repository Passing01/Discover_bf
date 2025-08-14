from rest_framework import serializers
from .models import Event, EventTicket, EventBooking

class EventTicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventTicket
        fields = '__all__'
        read_only_fields = ['event']

class EventSerializer(serializers.ModelSerializer):
    tickets = EventTicketSerializer(many=True, read_only=True)
    organizer = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Event
        fields = '__all__'
        read_only_fields = ['organizer']

class EventBookingSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    event = serializers.PrimaryKeyRelatedField(queryset=Event.objects.all())
    ticket = serializers.PrimaryKeyRelatedField(queryset=EventTicket.objects.all())
    
    class Meta:
        model = EventBooking
        fields = '__all__'
        read_only_fields = ['status', 'total_price', 'created_at']

    def validate(self, data):
        if data['ticket'].event != data['event']:
            raise serializers.ValidationError("The ticket does not belong to this event")
        
        if data['quantity'] <= 0:
            raise serializers.ValidationError("Quantity must be at least 1")
            
        if data['ticket'].quota and data['quantity'] > data['ticket'].quota:
            raise serializers.ValidationError("Not enough tickets available")
            
        return data

    def create(self, validated_data):
        validated_data['total_price'] = validated_data['quantity'] * validated_data['ticket'].price
        return super().create(validated_data)