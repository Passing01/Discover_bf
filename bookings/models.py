from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from django.utils import timezone

class HotelBooking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='hotel_bookings'
    )
    room = models.ForeignKey(
        'accommodations.Room',
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    checkin_date = models.DateField()
    checkout_date = models.DateField()
    guests = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    special_requests = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'hotel_bookings'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'status']),
            models.Index(fields=['room', 'checkin_date', 'checkout_date']),
        ]

    def __str__(self):
        return f"Booking #{self.id} - {self.room.hotel.name}"

    def is_active(self):
        return self.status in ['pending', 'confirmed'] and \
               self.checkout_date > timezone.now().date()

    def save(self, *args, **kwargs):
        if not self.pk:  # New booking
            nights = (self.checkout_date - self.checkin_date).days
            self.total_price = nights * self.room.night_price
        super().save(*args, **kwargs)

class EventBooking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='event_bookings'
    )
    event = models.ForeignKey(
        'events.Event',
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    ticket = models.ForeignKey(
        'events.EventTicket',
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    quantity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'event_bookings'
        ordering = ['-created_at']

    def __str__(self):
        return f"Event Booking #{self.id} - {self.event.name}"

    def save(self, *args, **kwargs):
        if not self.pk:  # New booking
            self.total_price = self.quantity * self.ticket.price
        super().save(*args, **kwargs)