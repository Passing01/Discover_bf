from django.db import models
from django.conf import settings

class LogAction(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, blank=True, null=True)
    action = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    performed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'logs_actions'

    def __str__(self):
        return f"Log {self.id}: {self.action}"

class AppStatistics(models.Model):
    date = models.DateField(unique=True)
    total_users = models.IntegerField(default=0)
    total_bookings = models.IntegerField(default=0)
    total_revenue = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_photos = models.IntegerField(default=0)

    class Meta:
        db_table = 'app_statistics'

    def __str__(self):
        return f"Stats for {self.date}"