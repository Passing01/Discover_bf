from rest_framework import serializers
from .models import Hotel, Room, ReviewHotel
from accounts.serializers import UserSerializer

class HotelSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    average_rating = serializers.SerializerMethodField()
    
    class Meta:
        model = Hotel
        fields = [
            'id', 'owner', 'name', 'type', 'description',
            'address', 'city', 'country', 'lat', 'lng',
            'phone', 'email', 'website', 'stars', 'is_active',
            'average_rating', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'average_rating']

    def get_average_rating(self, obj):
        return obj.average_rating()

class RoomSerializer(serializers.ModelSerializer):
    hotel = HotelSerializer(read_only=True)
    hotel_id = serializers.PrimaryKeyRelatedField(
        queryset=Hotel.objects.filter(is_active=True),
        source='hotel',
        write_only=True
    )
    is_available = serializers.SerializerMethodField()

    class Meta:
        model = Room
        fields = [
            'id', 'hotel', 'hotel_id', 'name', 'type',
            'description', 'capacity', 'night_price',
            'quantity', 'amenities', 'is_active',
            'is_available', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'is_available']

    def get_is_available(self, obj):
        request = self.context.get('request')
        if request and 'checkin_date' in request.query_params and \
           'checkout_date' in request.query_params:
            checkin = request.query_params['checkin_date']
            checkout = request.query_params['checkout_date']
            return obj.is_available(checkin, checkout)
        return True

class ReviewHotelSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_id = serializers.HiddenField(
        default=serializers.CurrentUserDefault()
    )
    hotel = HotelSerializer(read_only=True)
    hotel_id = serializers.PrimaryKeyRelatedField(
        queryset=Hotel.objects.filter(is_active=True),
        source='hotel',
        write_only=True
    )

    class Meta:
        model = ReviewHotel
        fields = [
            'id', 'user', 'user_id', 'hotel', 'hotel_id',
            'rating', 'title', 'comment', 'created_at',
            'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def validate_rating(self, value):
        if not 1 <= value <= 5:
            raise serializers.ValidationError(
                "Rating must be between 1 and 5"
            )
        return value

    def validate(self, data):
        user = self.context['request'].user
        hotel = data['hotel']
        if ReviewHotel.objects.filter(user=user, hotel=hotel).exists():
            raise serializers.ValidationError(
                "You have already reviewed this hotel"
            )
        return data