class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def __str__(self):
        return f"{self.title}, by {self.artist}"

    def __eq__(self, other):
        same_title = self.title == other.title
        return same_title and self.artist == other.artist


class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, song):
        if song in self.songs:
            print(f"Already there: {song}")
        else:
            self.songs.append(song)

    def __len__(self):
        return len(self.songs)

    def __str__(self):
        return f"{self.name}: {len(self)} songs"


song = Song("Paper Moon", "The Lanterns")
print(song)
other = Song("Paper Moon", "The Lanterns")
print(song == other)

playlist = Playlist("Study Mix")
playlist.add(song)
playlist.add(other)
playlist.add(Song("Down the River", "Martha Sun"))
print(len(playlist))
print(playlist)
