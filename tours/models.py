from django.db import models
from django.conf import settings

class Guide(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='guide_profile')
    bio = models.TextField(blank=True, null=True)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    languages_spoken = models.JSONField(default=list)
    is_certified = models.BooleanField(default=False)

    class Meta:
        db_table = 'guides'

    def __str__(self):
        return f"Guide {self.user.get_full_name()}"

class Tour(models.Model):
    guide = models.ForeignKey(Guide, on_delete=models.CASCADE, related_name='tours')
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    duration_hours = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    points_of_interest = models.JSONField(default=list)

    class Meta:
        db_table = 'tours'

    def __str__(self):
        return self.name

class TourBooking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE)
    schedule_date = models.DateField()
    status = models.CharField(max_length=20, default='pending')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    payment = models.ForeignKey('payments.Payment', on_delete=models.SET_NULL, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tour_bookings'