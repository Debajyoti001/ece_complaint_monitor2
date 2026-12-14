import sqlite3
from datetime import datetime, timedelta

DATABASE = "app.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            consumer_name TEXT NOT NULL,
            complaint_type TEXT NOT NULL,
            resolution_status TEXT NOT NULL,
            created_at TIMESTAMP NOT NULL
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM complaints")

    count = cursor.fetchone()[0]

    if count == 0:

        now = datetime.now()

        sample_data = [
            ("Rahul", "Power Cut", "Unresolved",
             (now - timedelta(hours=24)).isoformat()),

            ("Amit", "Meter Issue", "Resolved",
             (now - timedelta(hours=48)).isoformat()),

            ("Priya", "Voltage Problem", "Unresolved",
             (now - timedelta(hours=80)).isoformat()),

            ("Rohit", "Power Cut", "Unresolved",
             (now - timedelta(hours=100)).isoformat()),

            ("Sneha", "Billing Issue", "Resolved",
             (now - timedelta(hours=12)).isoformat())
        ]

        cursor.executemany("""
            INSERT INTO complaints
            (consumer_name, complaint_type, resolution_status, created_at)
            VALUES (?, ?, ?, ?)
        """, sample_data)

    conn.commit()
    conn.close()


def get_all_complaints():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM complaints ORDER BY id")

    complaints = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return complaints


def update_complaint_status(complaint_id, status):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        UPDATE complaints
        SET resolution_status = ?
        WHERE id = ?
    """, (status, complaint_id))

    updated = cursor.rowcount

    conn.commit()
    conn.close()

    return updated