from django import forms
from .models import Event, EventTicket

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'description', 'start_at', 'end_at', 'city', 'lat', 'lng', 'category', 'image']
        widgets = {
            'start_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class EventTicketForm(forms.ModelForm):
    class Meta:
        model = EventTicket
        fields = ['ticket_type', 'price', 'quota']