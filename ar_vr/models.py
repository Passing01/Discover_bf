from django.db import models

class ARLocation(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    lat = models.DecimalField(max_digits=9, decimal_places=6)
    lng = models.DecimalField(max_digits=9, decimal_places=6)
    media_type = models.CharField(max_length=20, choices=[
        ('3D', '3D Model'),
        ('video', 'Video'),
        ('audio', 'Audio'),
    ])
    media_url = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'ar_locations'

    def __str__(self):
        return self.name

class VRExperience(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    vr_file_url = models.URLField()
    duration_min = models.IntegerField()
    category = models.CharField(max_length=100)

    class Meta:
        db_table = 'vr_experiences'

    def __str__(self):
        return self.name