from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView
)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Event, EventTicket, EventBooking
from .forms import EventForm, EventTicketForm

# Event Views
class EventListView(ListView):
    model = Event
    template_name = 'events/event_list.html'
    context_object_name = 'events'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.request.GET.get('search'):
            queryset = queryset.filter(name__icontains=self.request.GET['search'])
        if self.request.GET.get('city'):
            queryset = queryset.filter(city__iexact=self.request.GET['city'])
        return queryset.order_by('start_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cities'] = Event.objects.values_list('city', flat=True).distinct()
        return context

class EventDetailView(DetailView):
    model = Event
    template_name = 'events/event_detail.html'
    context_object_name = 'event'

class EventCreateView(LoginRequiredMixin, CreateView):
    model = Event
    form_class = EventForm
    template_name = 'events/event_form.html'
    success_url = reverse_lazy('events:event-list')

    def form_valid(self, form):
        form.instance.organizer = self.request.user
        return super().form_valid(form)

class EventUpdateView(LoginRequiredMixin, UpdateView):
    model = Event
    form_class = EventForm
    template_name = 'events/event_form.html'
    success_url = reverse_lazy('events:event-list')

    def get_queryset(self):
        return super().get_queryset().filter(organizer=self.request.user)

# Ticket Views
class TicketCreateView(LoginRequiredMixin, CreateView):
    model = EventTicket
    form_class = EventTicketForm
    template_name = 'events/ticket_form.html'

    def get_success_url(self):
        return reverse_lazy('events:event-detail', kwargs={'pk': self.kwargs['event_id']})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['event'] = Event.objects.get(pk=self.kwargs['event_id'])
        return context

    def form_valid(self, form):
        form.instance.event = Event.objects.get(pk=self.kwargs['event_id'])
        return super().form_valid(form)

class TicketUpdateView(LoginRequiredMixin, UpdateView):
    model = EventTicket
    form_class = EventTicketForm
    template_name = 'events/ticket_form.html'

    def get_success_url(self):
        return reverse_lazy('events:event-detail', kwargs={'pk': self.kwargs['event_id']})

    def get_queryset(self):
        return super().get_queryset().filter(event__organizer=self.request.user)

# Booking Views
class BookingListView(LoginRequiredMixin, ListView):
    model = EventBooking
    template_name = 'events/booking_list.html'
    context_object_name = 'bookings'
    paginate_by = 10

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)

class BookingDetailView(LoginRequiredMixin, DetailView):
    model = EventBooking
    template_name = 'events/booking_detail.html'
    context_object_name = 'booking'

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)

class BookingCancelView(LoginRequiredMixin, UpdateView):
    model = EventBooking
    fields = []
    template_name = 'events/booking_confirm_cancel.html'

    def get_success_url(self):
        return reverse_lazy('events:booking-detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        form.instance.status = 'cancelled'
        return super().form_valid(form)

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user, status='pending')