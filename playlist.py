from dataclasses import dataclass, field


@dataclass(frozen=True)
class Track:
    id: str
    title: str
    artist: str


@dataclass
class Playlist:
    _tracks: list[Track] = field(default_factory=list, init=False, repr=False)

    @property
    def tracks(self) -> tuple[Track, ...]:
        """Return a read-only snapshot of the current order."""
        return tuple(self._tracks)

    def add(self, track: Track) -> None:
        if any(existing.id == track.id for existing in self._tracks):
            raise ValueError(f"duplicate track: {track.id}")
        self._tracks.append(track)

    def remove(self, track_id: str) -> Track:
        for index, track in enumerate(self._tracks):
            if track.id == track_id:
                return self._tracks.pop(index)
        raise KeyError(track_id)

    def move(self, source: int, target: int) -> None:
        """Move a track to its final zero-based index."""
        size = len(self._tracks)
        if not (0 <= source < size and 0 <= target < size):
            raise IndexError("playlist index out of range")
        self._tracks.insert(target, self._tracks.pop(source))


if __name__ == "__main__":
    playlist = Playlist()
    playlist.add(Track("1", "Утро", "Тихий город"))
    playlist.add(Track("2", "Маяк", "Тихий город"))
    playlist.move(1, 0)
    for position, track in enumerate(playlist.tracks, start=1):
        print(f"{position}. {track.artist} — {track.title}")
