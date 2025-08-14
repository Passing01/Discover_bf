from django.db import models
from django.conf import settings

class Location(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, blank=True, null=True)
    taxi = models.ForeignKey('transport.Taxi', on_delete=models.CASCADE, blank=True, null=True)
    bus = models.ForeignKey('transport.Bus', on_delete=models.CASCADE, blank=True, null=True)
    lat = models.DecimalField(max_digits=9, decimal_places=6)
    lng = models.DecimalField(max_digits=9, decimal_places=6)
    recorded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'locations'

    def __str__(self):
        return f"Location for {self.user or self.taxi or self.bus} at {self.recorded_at}"