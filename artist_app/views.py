import json

from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt

from utils.decorators import handle_exception

from .db_query import (create_album_from_json, create_artist_from_json,
                       get_album_by_id, get_artist_by_id, get_track_by_id)


@method_decorator([csrf_exempt, handle_exception],
                  name='dispatch')
class ArtistsView(View):

    def get(self, request):
        artist_id = request.GET.get('artistId')
        artist = get_artist_by_id(artist_id)
        return JsonResponse(artist._to_json())

    def post(self, request):
        data = json.loads(request.body)
        artist = create_artist_from_json(data)
        return JsonResponse(artist._to_json())


@method_decorator([csrf_exempt, handle_exception],
                  name='dispatch')
class AlbumsView(View):

    def get(self, request):
        album_id = request.GET.get('albumId')
        album = get_album_by_id(album_id)
        return JsonResponse(album._to_json())

    def post(self, request):
        data = json.loads(request.body)
        album = create_album_from_json(data)
        return JsonResponse(album._to_json())


@method_decorator([csrf_exempt, handle_exception],
                  name='dispatch')
class TracksView(View):

    def get(self, request):
        track_id = request.GET.get('trackId')
        track = get_track_by_id(track_id)
        return JsonResponse(track._to_json())

    def post(self, request):
        pass
