from rest_framework import serializers
from accommodations.serializers import RoomSerializer
from events.serializers import EventSerializer, EventTicketSerializer
from .models import HotelBooking, EventBooking
from accommodations.models import Room
from events.models import Event, EventTicket

class HotelBookingSerializer(serializers.ModelSerializer):
    room = RoomSerializer(read_only=True)
    room_id = serializers.PrimaryKeyRelatedField(
        queryset=Room.objects.all(),
        source='room',
        write_only=True
    )
    user = serializers.HiddenField(
        default=serializers.CurrentUserDefault()
    )

    class Meta:
        model = HotelBooking
        fields = '__all__'
        read_only_fields = ['status', 'total_price', 'created_at', 'updated_at']

class EventBookingSerializer(serializers.ModelSerializer):
    event = EventSerializer(read_only=True)
    event_id = serializers.PrimaryKeyRelatedField(
        queryset=Event.objects.all(),
        source='event',
        write_only=True
    )
    ticket = EventTicketSerializer(read_only=True)
    ticket_id = serializers.PrimaryKeyRelatedField(
        queryset=EventTicket.objects.all(),
        source='ticket',
        write_only=True
    )
    user = serializers.HiddenField(
        default=serializers.CurrentUserDefault()
    )

    class Meta:
        model = EventBooking
        fields = '__all__'
        read_only_fields = ['status', 'total_price', 'created_at', 'updated_at']