import unittest

from playlist import Playlist, Track


class PlaylistTests(unittest.TestCase):
    def setUp(self):
        self.playlist = Playlist()
        self.a = Track("a", "Alpha", "Artist")
        self.b = Track("b", "Beta", "Artist")
        self.c = Track("c", "Alpha", "Artist")
        for track in (self.a, self.b, self.c):
            self.playlist.add(track)

    def test_moves_first_track_to_final_position(self):
        self.playlist.move(0, 2)
        self.assertEqual(self.playlist.tracks, (self.b, self.c, self.a))

    def test_moves_last_track_to_first_position(self):
        self.playlist.move(2, 0)
        self.assertEqual(self.playlist.tracks, (self.c, self.a, self.b))

    def test_moving_to_same_index_preserves_order(self):
        self.playlist.move(1, 1)
        self.assertEqual(self.playlist.tracks, (self.a, self.b, self.c))

    def test_invalid_moves_are_atomic(self):
        for source, target in [(-1, 0), (0, -1), (3, 0), (0, 3)]:
            with self.subTest(source=source, target=target):
                with self.assertRaises(IndexError):
                    self.playlist.move(source, target)
                self.assertEqual(self.playlist.tracks, (self.a, self.b, self.c))

    def test_removes_by_id_even_when_titles_match(self):
        self.assertEqual(self.playlist.remove("c"), self.c)
        self.assertEqual(self.playlist.tracks, (self.a, self.b))

    def test_missing_and_duplicate_ids_are_rejected(self):
        with self.assertRaises(KeyError):
            self.playlist.remove("missing")
        with self.assertRaises(ValueError):
            self.playlist.add(Track("a", "Other title", "Other artist"))
        self.assertEqual(self.playlist.tracks, (self.a, self.b, self.c))

    def test_snapshot_is_immutable_and_does_not_change_with_the_playlist(self):
        snapshot = self.playlist.tracks
        self.assertIsInstance(snapshot, tuple)
        self.playlist.remove("a")
        self.assertEqual(snapshot, (self.a, self.b, self.c))
        self.assertEqual(self.playlist.tracks, (self.b, self.c))

    def test_instances_own_separate_lists(self):
        self.assertEqual(Playlist().tracks, ())
