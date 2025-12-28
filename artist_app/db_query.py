from django.utils import timezone

from utils.exceptions import BadRequestError, ConflictError, NotFoundError
from utils.utils import string_to_date

from .models import Album, Artist, Track


def validate_and_return_date(date_str: str | None):
    if date_str is None or len(date_str.strip()) == 0:
        date_str = timezone.now()
    else:
        date_str = string_to_date(date_str)
    return date_str


def _get_obj_by_id(model, _id: str | int, check_exists: bool = True):
    obj_filtered = model.objects.filter(id=_id)

    if check_exists is True and not obj_filtered.exists():
        raise NotFoundError(
            f"DB Object not found for model {model} and id {_id}")

    return obj_filtered.first()


def get_artist_by_id(_id: str | int) -> Artist:
    return _get_obj_by_id(Artist, _id, True)


def get_album_by_id(_id: str | int) -> Album:
    return _get_obj_by_id(Album, _id, True)


def get_track_by_id(_id: str | int) -> Track:
    return _get_obj_by_id(Track, _id, True)


def create_artist_from_json(data: dict) -> Artist:
    name = data.get('name')
    email = data.get('email')
    description = data.get('description')

    if Artist.objects.filter(email=email).exists():
        raise ConflictError(f"Artist with email {email} already exists!")

    return Artist.objects.create(
        name=name,
        email=email,
        description=description,
    )


def create_album_from_json(data: dict) -> Album:
    name = data.get('name')
    artist_id = data.get('artistId')
    release_date = data.get('releaseDate')

    # Validate & format release date
    release_date = validate_and_return_date(release_date)

    # Validate and fetch artist from DB
    try:
        artist = get_artist_by_id(artist_id)
    except NotFoundError:
        raise BadRequestError(f'Artist not found with id {artist_id}')

    return Album.objects.create(
        name=name,
        artist=artist,
        release_date=release_date,
    )
