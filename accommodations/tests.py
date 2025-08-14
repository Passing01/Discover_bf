from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from rest_framework import status
from .models import Hotel, Room, ReviewHotel
from datetime import date, timedelta

User = get_user_model()

class AccommodationsTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='adminpass'
        )
        self.hotelier = User.objects.create_user(
            username='hotelier',
            email='hotelier@example.com',
            password='hotelpass',
            role='hotelier'
        )
        self.user = User.objects.create_user(
            username='testuser',
            email='user@example.com',
            password='testpass'
        )
        self.hotel = Hotel.objects.create(
            owner=self.hotelier,
            name='Test Hotel',
            city='Test City',
            address='Test Address',
            lat=0.0,
            lng=0.0,
            phone='1234567890',
            email='hotel@example.com',
            stars=3
        )
        self.room = Room.objects.create(
            hotel=self.hotel,
            name='Standard Room',
            type='standard',
            capacity=2,
            night_price=100.00
        )
        self.tomorrow = date.today() + timedelta(days=1)
        self.next_week = date.today() + timedelta(days=7)

    def test_hotel_list(self):
        url = reverse('hotel-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_hotel_create_admin_only(self):
        url = reverse('hotel-list')
        data = {
            'name': 'New Hotel',
            'city': 'New City',
            'address': 'New Address',
            'lat': 1.0,
            'lng': 1.0,
            'phone': '0987654321',
            'email': 'new@example.com',
            'stars': 4
        }
        # Unauthenticated
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
        # Regular user
        self.client.force_authenticate(user=self.user)
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
        # Admin user
        self.client.force_authenticate(user=self.admin)
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['owner']['username'], 'admin')

    def test_room_availability(self):
        url = reverse('room-list', args=[self.hotel.id])
        # No dates - should show all rooms
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertTrue(response.data[0]['is_available'])
        
        # With dates - should show available rooms
        params = {
            'checkin_date': self.tomorrow,
            'checkout_date': self.next_week
        }
        response = self.client.get(url, params)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertTrue(response.data[0]['is_available'])

    def test_create_review(self):
        url = reverse('review-list', args=[self.hotel.id])
        data = {
            'rating': 4,
            'title': 'Great stay!',
            'comment': 'Had a wonderful time at this hotel.'
        }
        # Unauthenticated
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
        # Authenticated but hasn't stayed
        self.client.force_authenticate(user=self.user)
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)