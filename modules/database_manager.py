
import sqlite3
import json
from pathlib import Path


class DatabaseManager:
    def __init__(self):
        database_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "drone_security.db"
        )

        database_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.connection = sqlite3.connect(database_path)
        self.connection.row_factory = sqlite3.Row

        self.create_tables()

    def create_tables(self):
        cursor = self.connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS frames (
                frame_id INTEGER PRIMARY KEY,
                timestamp TEXT,
                location TEXT,
                latitude REAL,
                longitude REAL,
                altitude REAL,
                description TEXT,
                objects TEXT,
                activity TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                frame_id INTEGER,
                timestamp TEXT,
                location TEXT,
                event_summary TEXT,
                objects TEXT,
                activity TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                frame_id INTEGER,
                timestamp TEXT,
                location TEXT,
                alert_type TEXT,
                severity TEXT,
                message TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS telemetry (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                frame_id INTEGER,
                timestamp TEXT,
                latitude REAL,
                longitude REAL,
                altitude REAL,
                location TEXT
            )
        """)

        self.connection.commit()

    def save_frame(self, observation):
        self.connection.execute("""
            INSERT OR REPLACE INTO frames
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            observation["frame_id"],
            observation["timestamp"],
            observation["location"],
            observation["latitude"],
            observation["longitude"],
            observation["altitude"],
            observation["description"],
            json.dumps(observation["objects"]),
            observation["activity"]
        ))

        self.connection.commit()

    def save_event(self, event):
        self.connection.execute("""
            INSERT INTO events (
                frame_id, timestamp, location,
                event_summary, objects, activity
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            event["frame_id"],
            event["timestamp"],
            event["location"],
            event["event_summary"],
            json.dumps(event["objects"]),
            event["activity"]
        ))

        self.connection.commit()

    def save_alert(self, alert):
        self.connection.execute("""
            INSERT INTO alerts (
                frame_id, timestamp, location,
                alert_type, severity, message
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            alert["frame_id"],
            alert["timestamp"],
            alert["location"],
            alert["alert_type"],
            alert["severity"],
            alert["message"]
        ))

        self.connection.commit()

    def save_telemetry(self, observation):
        self.connection.execute("""
            INSERT INTO telemetry (
                frame_id, timestamp, latitude,
                longitude, altitude, location
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            observation["frame_id"],
            observation["timestamp"],
            observation["latitude"],
            observation["longitude"],
            observation["altitude"],
            observation["location"]
        ))

        self.connection.commit()

    def search_frames_by_object(self, object_name):
        rows = self.connection.execute("""
            SELECT * FROM frames
            WHERE objects LIKE ?
            ORDER BY timestamp
        """, (f'%"{object_name.lower()}"%',)).fetchall()

        return [dict(row) for row in rows]

    def search_frames_by_location(self, location):
        rows = self.connection.execute("""
            SELECT * FROM frames
            WHERE LOWER(location) = LOWER(?)
            ORDER BY timestamp
        """, (location,)).fetchall()

        return [dict(row) for row in rows]

    def get_all_alerts(self):
        rows = self.connection.execute("""
            SELECT * FROM alerts
            ORDER BY timestamp DESC
        """).fetchall()

        return [dict(row) for row in rows]

    def get_all_events(self):
        rows = self.connection.execute("""
            SELECT * FROM events
            ORDER BY timestamp
        """).fetchall()

        return [dict(row) for row in rows]

    def close(self):
        self.connection.close()
