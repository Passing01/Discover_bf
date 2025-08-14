from rest_framework import generics, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import HotelBooking, EventBooking
from .serializers import (
    HotelBookingSerializer,
    EventBookingSerializer
)
from .permissions import IsBookingOwner, CanCancelBooking
from django.utils import timezone
from django.db.models import Q
from django.views.generic import ListView, CreateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .forms import HotelBookingForm

class HotelBookingListCreateView(generics.ListCreateAPIView):
    serializer_class = HotelBookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'room__hotel']
    ordering_fields = ['checkin_date', 'created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        return HotelBooking.objects.filter(
            user=self.request.user
        ).select_related('room', 'room__hotel')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class HotelBookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = HotelBookingSerializer
    permission_classes = [permissions.IsAuthenticated, IsBookingOwner, CanCancelBooking]
    queryset = HotelBooking.objects.all()

    def perform_update(self, serializer):
        instance = serializer.instance
        if 'status' in serializer.validated_data and \
           serializer.validated_data['status'] == 'cancelled':
            # Add cancellation logic here
            pass
        serializer.save()

class EventBookingListCreateView(generics.ListCreateAPIView):
    serializer_class = EventBookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'event']
    ordering_fields = ['created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        return EventBooking.objects.filter(
            user=self.request.user
        ).select_related('event', 'ticket')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class EventBookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = EventBookingSerializer
    permission_classes = [permissions.IsAuthenticated, IsBookingOwner, CanCancelBooking]
    queryset = EventBooking.objects.all()


class BookingListView(LoginRequiredMixin, ListView):
    model = HotelBooking
    template_name = 'bookings/booking_list.html'
    context_object_name = 'bookings'
    paginate_by = 10

    def get_queryset(self):
        return HotelBooking.objects.filter(user=self.request.user).select_related('room', 'room__hotel')

class BookingCreateView(LoginRequiredMixin, CreateView):
    model = HotelBooking
    form_class = HotelBookingForm
    template_name = 'bookings/booking_create.html'
    success_url = reverse_lazy('bookings:booking_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class BookingDetailView(LoginRequiredMixin, DetailView):
    model = HotelBooking
    template_name = 'bookings/booking_detail.html'
    context_object_name = 'booking'

    def get_queryset(self):
        return HotelBooking.objects.filter(user=self.request.user).select_related('room', 'room__hotel')