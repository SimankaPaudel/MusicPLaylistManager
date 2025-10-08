# song.py
class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration  # in minutes
        self.upvotes = 0
        

    def __str__(self):
        return f"{self.title} by {self.artist} ({self.duration} min,Upvotes: {self.upvotes})"
