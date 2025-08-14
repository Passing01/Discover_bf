from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone

class Hotel(models.Model):
    HOTEL_TYPES = (
        ('hotel', 'Hotel'),
        ('hostel', 'Hostel'),
        ('bnb', 'Bed and Breakfast'),
        ('resort', 'Resort'),
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_hotels'
    )
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=20, choices=HOTEL_TYPES, default='hotel')
    description = models.TextField()
    address = models.TextField()
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=255, default='Burkina Faso')
    lat = models.DecimalField(max_digits=9, decimal_places=6)
    lng = models.DecimalField(max_digits=9, decimal_places=6)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    website = models.URLField(blank=True, null=True)
    stars = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'hotels'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['city']),
            models.Index(fields=['stars']),
            models.Index(fields=['owner', 'is_active']),
        ]

    def __str__(self):
        return f"{self.name} ({self.city})"

    def average_rating(self):
        return self.reviews.aggregate(models.Avg('rating'))['rating__avg'] or 0

    def available_rooms(self, checkin_date, checkout_date):
        booked_rooms = HotelBooking.objects.filter(
            room__hotel=self,
            checkin_date__lt=checkout_date,
            checkout_date__gt=checkin_date,
            status__in=['pending', 'confirmed']
        ).values_list('room_id', flat=True)
        return self.rooms.exclude(id__in=booked_rooms)

class Room(models.Model):
    ROOM_TYPES = (
        ('single', 'Single Room'),
        ('double', 'Double Room'),
        ('suite', 'Suite'),
        ('dorm', 'Dormitory'),
    )

    hotel = models.ForeignKey(
        Hotel,
        on_delete=models.CASCADE,
        related_name='rooms'
    )
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=ROOM_TYPES)
    description = models.TextField(blank=True, null=True)
    capacity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )
    night_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    quantity = models.PositiveIntegerField(default=1)
    amenities = models.JSONField(default=list)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'rooms'
        ordering = ['night_price']
        indexes = [
            models.Index(fields=['hotel', 'is_active']),
            models.Index(fields=['type', 'capacity']),
        ]

    def __str__(self):
        return f"{self.hotel.name} - {self.name}"

    def is_available(self, checkin_date, checkout_date):
        bookings = self.bookings.filter(
            checkin_date__lt=checkout_date,
            checkout_date__gt=checkin_date,
            status__in=['pending', 'confirmed']
        ).count()
        return bookings < self.quantity

class ReviewHotel(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='hotel_reviews'
    )
    hotel = models.ForeignKey(
        Hotel,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    rating = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    title = models.CharField(max_length=100)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'hotel_reviews'
        ordering = ['-created_at']
        unique_together = ['user', 'hotel']
        indexes = [
            models.Index(fields=['hotel', 'rating']),
        ]

    def __str__(self):
        return f"Review by {self.user.username} for {self.hotel.name}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # Update hotel average rating
        self.hotel.save()