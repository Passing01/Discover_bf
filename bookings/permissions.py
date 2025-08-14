from rest_framework import permissions

class IsBookingOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user

class CanCancelBooking(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method not in ['PATCH', 'DELETE']:
            return True
        return obj.user == request.user and obj.status in ['pending', 'confirmed']