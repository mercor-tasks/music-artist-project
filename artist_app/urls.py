from django.urls import path

from . import views

urlpatterns = [
    path('artists', views.ArtistsView.as_view()),
    path('albums', views.AlbumsView.as_view()),
    path('tracks', views.TracksView.as_view()),
]
