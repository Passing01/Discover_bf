from django.db import models
from django.conf import settings

class BusCompany(models.Model):
    name = models.CharField(max_length=255)
    contact = models.CharField(max_length=100)
    logo_uri = models.URLField(blank=True, null=True)

    class Meta:
        db_table = 'bus_companies'

    def __str__(self):
        return self.name

class Bus(models.Model):
    company = models.ForeignKey(BusCompany, on_delete=models.CASCADE, related_name='buses')
    name = models.CharField(max_length=255)
    capacity = models.IntegerField()
    departure_city = models.CharField(max_length=100)
    destination_city = models.CharField(max_length=100)
    approx_duration = models.DurationField()
    distance_km = models.DecimalField(max_digits=10, decimal_places=2)
    base_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'buses'

    def __str__(self):
        return f"{self.company.name} - {self.name}"

class BusRoute(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='routes')
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()

    class Meta:
        db_table = 'bus_routes'

    def __str__(self):
        return f"Route {self.id} for {self.bus}"

class BusSchedule(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='schedules')
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()
    base_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'bus_schedules'

    def __str__(self):
        return f"Schedule {self.id} for {self.bus}"

class Taxi(models.Model):
    driver = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='taxis')
    plate = models.CharField(max_length=20)
    model = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    pricing_per_km = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'taxis'

    def __str__(self):
        return f"Taxi {self.plate} ({self.driver})"

class Ride(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    taxi = models.ForeignKey(Taxi, on_delete=models.CASCADE)
    pickup_lat = models.DecimalField(max_digits=9, decimal_places=6)
    pickup_lng = models.DecimalField(max_digits=9, decimal_places=6)
    drop_lat = models.DecimalField(max_digits=9, decimal_places=6)
    drop_lng = models.DecimalField(max_digits=9, decimal_places=6)
    distance_km = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default='requested')
    requested_at = models.DateTimeField(auto_now_add=True)
    payment = models.ForeignKey('payments.Payment', on_delete=models.SET_NULL, blank=True, null=True)

    class Meta:
        db_table = 'rides'

    def __str__(self):
        return f"Ride {self.id} by {self.user}"

class BusBooking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    schedule = models.ForeignKey(BusSchedule, on_delete=models.CASCADE)
    seats_reserved = models.IntegerField()
    status = models.CharField(max_length=20, default='pending')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    payment = models.ForeignKey('payments.Payment', on_delete=models.SET_NULL, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'bus_bookings'