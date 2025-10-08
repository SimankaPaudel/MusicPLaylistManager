# utils.py
import random

def filter_songs(library, artist):
    """Return a list of songs by the given artist."""
    return [song for song in library if song.artist.lower() == artist.lower()]

def shuffle_playlist(playlist):
    """Recursively shuffle a Playlist (linked list)."""
    songs = playlist.to_list()  # Convert linked list to a list
    _recursive_shuffle(songs, len(songs))
    playlist.clear()            # Clear current playlist
    for song in songs:          # Rebuild playlist in shuffled order
        playlist.add_song(song)

def _recursive_shuffle(arr, n):
    """Helper function: recursively shuffle a list in place."""
    if n <= 1:
        return
    # Pick a random index from 0 to n-1
    i = random.randint(0, n - 1)
    # Swap the last element with element at i
    arr[i], arr[n - 1] = arr[n - 1], arr[i]
    # Recur for the rest
    _recursive_shuffle(arr, n - 1)
