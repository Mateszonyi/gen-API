import os
import lyricsgenius
import random


def get_genius():
    genius = lyricsgenius.Genius(os.getenv('GENIUS_TOKEN'), verbose=True)
    return genius


def artist_choosing(genius):
    artist_input = input('Add meg a kedvenc előadód nevét:  ')
    artist = genius.search(artist_input)
    artist_id = artist['hits'][0]['result']['primary_artist']['id']
    return artist_id



def get_album_titles(artist_id, genius):
    all_albums = []

    limit = 10
    page = 1
    albums = genius.artist_albums(artist_id, page=page)

    while albums['next_page'] and page < limit:
        all_albums += albums['albums']
        page = albums['next_page']
        albums = genius.artist_albums(artist_id, page=page)

    all_albums += albums['albums']
    album_titles  = []

    for album in all_albums:
        album_titles.append(album['full_title'])

    for index, title in enumerate(album_titles):
        print(index + 1, title)
    return album_titles, all_albums


def album_choosing(album_titles, all_albums):

    choice = int(input('Add meg melyik albumból szeretnél egy számot: '))
    chosen_album = album_titles[choice-1]

    chosen_album_id = None
    for album in all_albums:
        if album['full_title'] == chosen_album:
            chosen_album_id = album['id']
            break
    return chosen_album_id

def get_track_lyrics(genius, chosen_album_id):
    all_tracks = genius.album_tracks(chosen_album_id)

    track_titles = []
    for track in all_tracks['tracks']:
        track_titles.append(track['song']['full_title'])

    random_track = random.choice(track_titles)

    track_lyrics = genius.search_song(title=random_track, get_full_info=False)
    print('Most ki kell találnod melyik szám ez az albumból.')
    print(track_lyrics.to_dict()['lyrics'])
    return random_track



def userguess(random_track):
    response = input('Melyik szám ez? ')
    if response == random_track:
        print('Helyes megoldás!')
    else:
        print('Helytelen megoldás!')
        print(f'A helyes megoldás: {random_track}')


def main():
    print('Ebben a programban egy előadót kell kiválasztanod, akinek felsorolom az összes albumját. Ebből kell kiválasztanod az egyik albumot, amelyből egy véletlenszerű számnak a dalszövegét jelenítem meg. Neked ezt kell kitalálnod! Hajrá!')
    genius = get_genius()
    artist_id = artist_choosing(genius)
    album_titles, all_albums = get_album_titles(artist_id, genius)
    chosen_album_id = album_choosing(album_titles, all_albums)
    random_track = get_track_lyrics(genius, chosen_album_id)
    userguess(random_track)

main()