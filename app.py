import json
import logging
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

import psycopg
from psycopg.rows import dict_row


TRACK_FIELDS = ("title", "artist", "genre")
MAX_BODY_BYTES = 16_384


def connect():
    return psycopg.connect(connect_timeout=3, row_factory=dict_row)


def initialize():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tracks (
                id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                title varchar(120) NOT NULL,
                artist varchar(120) NOT NULL,
                genre varchar(120) NOT NULL
            )
        """)


def track_from_payload(data):
    if not isinstance(data, dict):
        raise ValueError("the request must be a JSON object")
    track = {}
    for field in TRACK_FIELDS:
        value = data.get(field)
        if not isinstance(value, str) or not 1 <= len(value.strip()) <= 120 or "\x00" in value:
            raise ValueError(f"{field} must contain 1–120 characters")
        track[field] = value.strip()
    return track


def create_track(track):
    with connect() as db:
        return db.execute("""
            INSERT INTO tracks (title, artist, genre)
            VALUES (%(title)s, %(artist)s, %(genre)s)
            RETURNING id, title, artist, genre
        """, track).fetchone()


def list_tracks(artist, genre):
    with connect() as db:
        return db.execute("""
            SELECT id, title, artist, genre
            FROM tracks
            WHERE (%(artist)s::text IS NULL
                   OR strpos(lower(artist), lower(%(artist)s)) > 0)
              AND (%(genre)s::text IS NULL OR lower(genre) = lower(%(genre)s))
            ORDER BY id
        """, {"artist": artist, "genre": genre}).fetchall()


class CatalogHandler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        encoded = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def database_error(self):
        logging.exception("Database request failed")
        self.send_json(503, {"error": "database unavailable"})

    def do_GET(self):
        url = urlsplit(self.path)
        try:
            if url.path == "/health":
                with connect() as db:
                    db.execute("SELECT id FROM tracks LIMIT 1")
                self.send_json(200, {"status": "ok"})
            elif url.path == "/tracks":
                filters = parse_qs(url.query)
                artist = filters.get("artist", [""])[0].strip() or None
                genre = filters.get("genre", [""])[0].strip() or None
                if any(value and "\x00" in value for value in (artist, genre)):
                    self.send_json(400, {"error": "invalid filter"})
                    return
                self.send_json(200, list_tracks(artist, genre))
            else:
                self.send_json(404, {"error": "route not found"})
        except psycopg.Error:
            self.database_error()

    def do_POST(self):
        if urlsplit(self.path).path != "/tracks":
            self.send_json(404, {"error": "route not found"})
            return
        if self.headers.get_content_type() != "application/json":
            self.send_json(415, {"error": "Content-Type must be application/json"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length > MAX_BODY_BYTES:
                self.send_json(413, {"error": "request body too large"})
                return
            if length <= 0:
                raise ValueError("a JSON object is required")
            track = track_from_payload(json.loads(self.rfile.read(length)))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "invalid JSON"})
            return
        except ValueError as exc:
            self.send_json(400, {"error": str(exc)})
            return
        try:
            self.send_json(201, create_track(track))
        except psycopg.Error:
            self.database_error()


if __name__ == "__main__":
    initialize()
    with ThreadingHTTPServer(("0.0.0.0", 8000), CatalogHandler) as server:
        server.serve_forever()
