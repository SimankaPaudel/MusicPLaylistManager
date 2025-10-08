# playlist.py

class Node:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None

class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_song(self, song):
        new_node = Node(song)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

    def play_next(self):
        if not self.head:
            return None
        song = self.head.song
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        else:
            self.tail = None
        return song

    def play_previous(self):
        if not self.tail:
            return None
        song = self.tail.song
        self.tail = self.tail.prev
        if self.tail:
            self.tail.next = None
        else:
            self.head = None
        return song

    def show(self):
        current = self.head
        i = 1
        while current:
            print(f"{i}. {current.song}")
            current = current.next
            i += 1

    def to_list(self):
        current = self.head
        songs = []
        while current:
            songs.append(current.song)
            current = current.next
        return songs

    def from_list(self, songs):
        self.head = self.tail = None
        for song in songs:
            self.add_song(song)

    def clear(self):
        """Clear the playlist completely."""
        self.head = None
        self.tail = None
