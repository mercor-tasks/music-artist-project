from django.contrib import admin

from .models import Album, Artist, Track

admin.site.register(
    [
        Album,
        Artist,
        Track,
    ]
)
