from django.contrib import admin
from .models import Event, EventTicket, EventBooking

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'organizer', 'city', 'start_at', 'end_at')
    list_filter = ('city', 'category')
    search_fields = ('name', 'description')

@admin.register(EventTicket)
class EventTicketAdmin(admin.ModelAdmin):
    list_display = ('event', 'ticket_type', 'price', 'quota')
    list_filter = ('event',)

@admin.register(EventBooking)
class EventBookingAdmin(admin.ModelAdmin):
    list_display = ('event', 'user', 'ticket', 'quantity', 'status')
    list_filter = ('status', 'event')