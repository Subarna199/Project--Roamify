"""
Roamify - Database Setup Script
Run this ONCE to create the database: python setup_db.py
Run again any time you add new rows to destinations.csv
"""

import sqlite3
import csv
import os

DB_PATH  = "roamify.db"
CSV_PATH = "destinations.csv"


def create_database():
    conn   = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS destinations (
            id                         INTEGER PRIMARY KEY AUTOINCREMENT,
            destination_city           TEXT    NOT NULL,
            start_date                 TEXT    NOT NULL,
            end_date                   TEXT    NOT NULL,
            num_travelers              INTEGER NOT NULL,
            avg_flight_price           REAL    NOT NULL,
            avg_hotel_price_per_night  REAL    NOT NULL,
            nights                     INTEGER NOT NULL,
            avg_daily_food_cost        REAL    NOT NULL,
            local_transport_daily_cost REAL    NOT NULL,
            activity_avg_cost          REAL    NOT NULL,
            currency                   TEXT    NOT NULL
        )
    """)
    conn.commit()
    print("✅ Table ready.")
    return conn, cursor


def seed_from_csv(conn, cursor):
    if not os.path.exists(CSV_PATH):
        print(f"⚠️  '{CSV_PATH}' not found.")
        return

    cursor.execute("DELETE FROM destinations")
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = []
        for row in reader:
            rows.append((
                row["destination_city"].strip(),
                row["start_date"].strip(),
                row["end_date"].strip(),
                int(row["num_travelers"]),
                float(row["avg_flight_price"]),
                float(row["avg_hotel_price_per_night"]),
                int(row["nights"]),
                float(row["avg_daily_food_cost"]),
                float(row["local_transport_daily_cost"]),
                float(row["activity_avg_cost"]),
                row["currency"].strip(),
            ))

    cursor.executemany("""
        INSERT INTO destinations (
            destination_city, start_date, end_date, num_travelers,
            avg_flight_price, avg_hotel_price_per_night, nights,
            avg_daily_food_cost, local_transport_daily_cost,
            activity_avg_cost, currency
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, rows)
    conn.commit()
    print(f"✅ Seeded {len(rows)} destinations from CSV.")


def show_preview(cursor):
    cursor.execute("SELECT id, destination_city, currency FROM destinations")
    print("\n📍 Cities in database:")
    for r in cursor.fetchall():
        print(f"   [{r[0]}] {r[1]} ({r[2]})")


if __name__ == "__main__":
    conn, cursor = create_database()
    seed_from_csv(conn, cursor)
    show_preview(cursor)
    conn.close()
    print(f"\n🎉 Done! Database saved at: {os.path.abspath(DB_PATH)}")
