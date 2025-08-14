from django.db import models
from django.conf import settings

class Photo(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    file_url = models.URLField()
    taken_at = models.DateTimeField(auto_now_add=True)
    lat = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    lng = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    labels = models.JSONField(default=list, blank=True)

    class Meta:
        db_table = 'photos'

    def __str__(self):
        return f"Photo {self.id} by {self.user}"

class Album(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    cover_photo = models.ForeignKey(Photo, on_delete=models.SET_NULL, blank=True, null=True, related_name='+')

    class Meta:
        db_table = 'albums'

    def __str__(self):
        return f"Album {self.name} by {self.user}"

class AlbumPhoto(models.Model):
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='photos')
    photo = models.ForeignKey(Photo, on_delete=models.CASCADE)

    class Meta:
        db_table = 'album_photos'

class Video(models.Model):
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='videos')
    file_url = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)
    duration_sec = models.IntegerField()
    theme = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'videos_creees'