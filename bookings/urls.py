from django.urls import path
from .views import (
    HotelBookingListCreateView,
    HotelBookingDetailView,
    EventBookingListCreateView,
    EventBookingDetailView
)
from .views import BookingListView, BookingCreateView, BookingDetailView

app_name = 'bookings'

urlpatterns = [
    path('hotels/', HotelBookingListCreateView.as_view(), name='hotel-booking-list'),
    path('hotels/<int:pk>/', HotelBookingDetailView.as_view(), name='hotel-booking-detail'),
    path('events/', EventBookingListCreateView.as_view(), name='event-booking-list'),
    path('events/<int:pk>/', EventBookingDetailView.as_view(), name='event-booking-detail'),
    path('', BookingListView.as_view(), name='booking_list'),
    path('new/', BookingCreateView.as_view(), name='booking_create'),
    path('<int:pk>/', BookingDetailView.as_view(), name='booking_detail'),
]