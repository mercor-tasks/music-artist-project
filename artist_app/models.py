from django.db import models
from django.forms import model_to_dict
from django.utils import timezone


class SerializableModel():

    def _to_json(self):
        return model_to_dict(self)


class Artist(models.Model, SerializableModel):
    name = models.CharField(max_length=128)
    email = models.EmailField(max_length=256, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Album(models.Model, SerializableModel):
    name = models.CharField(max_length=256)
    release_date = models.DateField(default=timezone.now)
    artist = models.ForeignKey(Artist,
                               on_delete=models.CASCADE,
                               related_name='albums')

    def __str__(self):
        return f'{self.artist} - {self.name}'

    def _to_json(self):
        data = super()._to_json()
        data['artist'] = self.artist.name
        return data


class Track(models.Model):
    name = models.CharField(max_length=256)
    release_date = models.DateField(default=timezone.now)
    artists = models.ManyToManyField(Artist,
                                     related_name='tracks')
    album = models.ForeignKey(Album,
                              on_delete=models.CASCADE,
                              related_name='tracks')

    # Low, mid and high quality track files locations
    track_file_low_q = models.TextField(null=True, blank=True)
    track_file_mid_q = models.TextField(null=True, blank=True)
    track_file_high_q = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

    def _to_json(self):
        return {
            'name': self.name,
            'release_date': self.release_date,
            'album': self.album.name,
            'artists': [a.name for a in self.artists.all()],
        }
