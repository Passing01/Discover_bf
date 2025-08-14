from rest_framework import permissions

class IsHotelOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user

class CanCreateReview(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method != 'POST':
            return True
        
        # Check if user has stayed at this hotel
        hotel_id = request.data.get('hotel_id')
        if not hotel_id:
            return False
            
        from bookings.models import HotelBooking
        has_stayed = HotelBooking.objects.filter(
            user=request.user,
            room__hotel_id=hotel_id,
            status='completed'
        ).exists()
        return has_stayed