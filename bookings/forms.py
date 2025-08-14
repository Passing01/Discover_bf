from django import forms
from .models import HotelBooking
from accommodations.models import Room
from django.core.exceptions import ValidationError
from django.utils import timezone

class HotelBookingForm(forms.ModelForm):
    class Meta:
        model = HotelBooking
        fields = ['room', 'checkin_date', 'checkout_date', 'guests', 'special_requests']
        widgets = {
            'checkin_date': forms.DateInput(attrs={'type': 'date'}),
            'checkout_date': forms.DateInput(attrs={'type': 'date'}),
            'special_requests': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['room'].queryset = Room.objects.filter(is_active=True)

    def clean(self):
        cleaned_data = super().clean()
        checkin_date = cleaned_data.get('checkin_date')
        checkout_date = cleaned_data.get('checkout_date')
        room = cleaned_data.get('room')

        if checkin_date and checkout_date:
            if checkin_date < timezone.now().date():
                raise ValidationError("Check-in date cannot be in the past")
            
            if checkout_date <= checkin_date:
                raise ValidationError("Check-out date must be after check-in date")

            if room and not room.is_available(checkin_date, checkout_date):
                raise ValidationError("This room is not available for the selected dates")

        return cleaned_data