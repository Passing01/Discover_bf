from django import forms
from .models import Hotel, Room, ReviewHotel

class HotelForm(forms.ModelForm):
    class Meta:
        model = Hotel
        fields = ['name', 'type', 'description', 'address', 'city', 'country', 
                 'lat', 'lng', 'phone', 'email', 'website', 'stars']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ['name', 'type', 'description', 'capacity', 'night_price', 
                 'quantity', 'amenities', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'amenities': forms.Textarea(attrs={'rows': 2}),
        }

class ReviewForm(forms.ModelForm):
    class Meta:
        model = ReviewHotel
        fields = ['rating', 'title', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 4}),
        }