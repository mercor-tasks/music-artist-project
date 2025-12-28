This is a music uploading application for artists. This app only handles artist side of it, no user handling about listening and stuff.
Following are the features this service offers.

1. Create Artist Profile

- Each artist has an unique email
- If same email is received twice, a validation error is thrown

Following json is passed while creating an artist

```json
{
  "name": "Taylor Swift",
  "email": "t.swift@hii.com",
  "description": "Taylor Swift is a globally influential American singer-songwriter known for her autobiographical, narrative lyrics that span country, pop, folk, and rock, blending personal experiences with genre-bending sounds and massive commercial success, becoming one of the best-selling artists ever and a cultural icon with a massive fanbase"
}
```

2. Create an Album

- this needs an album name, artist id, and release date.
- artist id must be present in the system and is validated before creating the album.

Following json is passed while creating an album

```json
{
  "name": "End Game",
  "artistId": "3",
  "releaseDate": "2013-01-01"
}
```

3. Create A Track

- This needs a name, release date, list of artist ids, album id, and at least one of the low, mid or high quality track files path.
- Release date is mandatory even though it defaults to timezone.now in models file. It should be validated against the date format mentioned in the codebase.
- Other than the release date validation, all the following conditions must be validated. (should return 400 if any of these conditions fail)
  - Artists list cannot be empty or null, and Artists must exist in the DB against the provided ids.
  - Album cannot be null, and Album must exist in the DB against the provided id.
  - At least one of `track_file_low_q`, `track_file_mid_q`, `track_file_high_q` must be present and non empty (after stripping) in the incoming request. Otherwise a validation error should be thrown with appropriate message.

Following json is passed while creating a track

```json
{
  "name": "End Game",
  "releaseDate": "2013-01-01",
  "artists": [104, 354, 8898],
  "album": 98,
  "track_file_low_q": "/path/to/low_q_file",
  "track_file_mid_q": "/path/to/mid_q_file",
  "track_file_high_q": "/path/to/high_q_file"
}
```
