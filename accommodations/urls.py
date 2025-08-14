from django.urls import path
from .views import (
    HotelListView, HotelDetailView, RoomDetailView,
    ReviewCreateView, HotelCreateView, HotelUpdateView
)

app_name = 'accommodations'

urlpatterns = [
    path('', HotelListView.as_view(), name='hotel_list'),
    path('new/', HotelCreateView.as_view(), name='hotel_create'),
    path('<int:pk>/', HotelDetailView.as_view(), name='hotel_detail'),
    path('<int:pk>/edit/', HotelUpdateView.as_view(), name='hotel_update'),
    path('<int:hotel_id>/rooms/<int:pk>/', RoomDetailView.as_view(), name='room_detail'),
    path('<int:hotel_id>/reviews/new/', ReviewCreateView.as_view(), name='review_create'),
]