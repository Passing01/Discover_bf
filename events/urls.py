from django.urls import path
from .views import (
    EventListView, EventDetailView, EventCreateView, EventUpdateView,
    TicketCreateView, TicketUpdateView,
    BookingListView, BookingDetailView, BookingCancelView
)

app_name = 'events'

urlpatterns = [
    # Event URLs
    path('', EventListView.as_view(), name='event-list'),
    path('create/', EventCreateView.as_view(), name='event-create'),
    path('<int:pk>/', EventDetailView.as_view(), name='event-detail'),
    path('<int:pk>/update/', EventUpdateView.as_view(), name='event-update'),
    
    # Ticket URLs
    path('<int:event_id>/tickets/create/', TicketCreateView.as_view(), name='ticket-create'),
    path('<int:event_id>/tickets/<int:pk>/update/', TicketUpdateView.as_view(), name='ticket-update'),
    
    # Booking URLs
    path('bookings/', BookingListView.as_view(), name='booking-list'),
    path('bookings/<int:pk>/', BookingDetailView.as_view(), name='booking-detail'),
    path('bookings/<int:pk>/cancel/', BookingCancelView.as_view(), name='booking-cancel'),
]