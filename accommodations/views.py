from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from .models import Hotel, Room, ReviewHotel
from .forms import HotelForm, RoomForm, ReviewForm

class HotelListView(ListView):
    model = Hotel
    template_name = 'accommodations/hotel_list.html'
    context_object_name = 'hotels'
    paginate_by = 10

    def get_queryset(self):
        queryset = Hotel.objects.filter(is_active=True)
        city = self.request.GET.get('city')
        if city:
            queryset = queryset.filter(city__iexact=city)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cities'] = Hotel.objects.values_list('city', flat=True).distinct()
        return context

class HotelDetailView(DetailView):
    model = Hotel
    template_name = 'accommodations/hotel_detail.html'
    context_object_name = 'hotel'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rooms'] = self.object.rooms.filter(is_active=True)
        context['reviews'] = self.object.reviews.all().order_by('-created_at')[:5]
        return context

class RoomDetailView(DetailView):
    model = Room
    template_name = 'accommodations/room_detail.html'
    context_object_name = 'room'

    def get_queryset(self):
        return Room.objects.filter(hotel_id=self.kwargs['hotel_id'], is_active=True)

class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = ReviewHotel
    form_class = ReviewForm
    template_name = 'accommodations/review_create.html'

    def get_success_url(self):
        return reverse_lazy('accommodations:hotel_detail', kwargs={'pk': self.kwargs['hotel_id']})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['hotel'] = get_object_or_404(Hotel, pk=self.kwargs['hotel_id'])
        return context

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.hotel = get_object_or_404(Hotel, pk=self.kwargs['hotel_id'])
        return super().form_valid(form)

class HotelCreateView(LoginRequiredMixin, CreateView):
    model = Hotel
    form_class = HotelForm
    template_name = 'accommodations/hotel_form.html'
    success_url = reverse_lazy('accommodations:hotel_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class HotelUpdateView(LoginRequiredMixin, UpdateView):
    model = Hotel
    form_class = HotelForm
    template_name = 'accommodations/hotel_form.html'
    success_url = reverse_lazy('accommodations:hotel_list')

    def get_queryset(self):
        return Hotel.objects.filter(owner=self.request.user)