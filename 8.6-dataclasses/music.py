from dataclasses import dataclass, field


@dataclass
class Song:
    title: str
    artist: str
    seconds: int = 180


@dataclass
class Playlist:
    name: str
    songs: list[Song] = field(default_factory=list)

    def add(self, song):
        if song not in self.songs:
            self.songs.append(song)

    def length(self):
        return sum([s.seconds for s in self.songs])


song = Song("Paper Moon", "The Lanterns", 200)
other = Song("Paper Moon", "The Lanterns", 200)
print(song)
print(song == other)

playlist = Playlist("Study Mix")
playlist.add(song)
playlist.add(other)
playlist.add(Song("Down the River", "Martha Sun"))
print(len(playlist.songs), playlist.length())
