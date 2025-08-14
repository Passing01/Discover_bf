from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from rest_framework import status
from accommodations.models import Hotel, Room
from .models import HotelBooking
from datetime import date, timedelta

User = get_user_model()

class BookingsTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='user@example.com',
            password='testpass'
        )
        self.hotelier = User.objects.create_user(
            username='hotelier',
            email='hotelier@example.com',
            password='hotelpass',
            role='hotelier'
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

    def test_create_hotel_booking(self):
        self.client.force_authenticate(user=self.user)
        url = reverse('hotel-booking-list')
        data = {
            'room_id': self.room.id,
            'checkin_date': self.tomorrow,
            'checkout_date': self.next_week,
            'guests': 2
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['status'], 'pending')
        self.assertEqual(float(response.data['total_price']), 600.00)

    def test_cancel_booking(self):
        booking = HotelBooking.objects.create(
            user=self.user,
            room=self.room,
            checkin_date=self.tomorrow,
            checkout_date=self.next_week,
            guests=2,
            total_price=600.00
        )
        self.client.force_authenticate(user=self.user)
        url = reverse('hotel-booking-detail', args=[booking.id])
        data = {'status': 'cancelled'}
        response = self.client.patch(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        booking.refresh_from_db()
        self.assertEqual(booking.status, 'cancelled')

    def test_booking_list_only_own(self):
        # Create booking for our user
        booking1 = HotelBooking.objects.create(
            user=self.user,
            room=self.room,
            checkin_date=self.tomorrow,
            checkout_date=self.next_week,
            guests=2,
            total_price=600.00
        )
        # Create booking for another user
        other_user = User.objects.create_user(
            username='other',
            email='other@example.com',
            password='otherpass'
        )
        booking2 = HotelBooking.objects.create(
            user=other_user,
            room=self.room,
            checkin_date=self.tomorrow,
            checkout_date=self.next_week,
            guests=1,
            total_price=600.00
        )
        
        self.client.force_authenticate(user=self.user)
        url = reverse('hotel-booking-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['id'], booking1.id)