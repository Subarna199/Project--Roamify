"""
Roamify - Flask Backend Server
Run this file to start the web app: python app.py
Then open your browser at: http://127.0.0.1:5000
"""

from flask import Flask, render_template, jsonify, request
import sqlite3
import os

app = Flask(__name__)
DB_PATH = "roamify.db"


def get_db():
    """Connect to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# ── ROUTES ────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    """Serve the main web page."""
    return render_template("index.html")


@app.route("/api/destinations")
def get_destinations():
    """Return all unique destinations from the database."""
    conn = get_db()
    rows = conn.execute(
        "SELECT DISTINCT destination_city, currency FROM destinations ORDER BY destination_city"
    ).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.route("/api/city/<city_name>")
def get_city(city_name):
    """Return data for a specific city."""
    conn = get_db()
    row = conn.execute(
        "SELECT * FROM destinations WHERE LOWER(destination_city) = LOWER(?) LIMIT 1",
        (city_name,)
    ).fetchone()
    conn.close()
    if row:
        return jsonify(dict(row))
    return jsonify({"error": "City not found"}), 404


@app.route("/api/calculate")
def calculate():
    """Calculate total trip cost for given city, travelers, and nights."""
    city      = request.args.get("city", "")
    travelers = int(request.args.get("travelers", 2))
    nights    = int(request.args.get("nights", 7))

    conn = get_db()
    row = conn.execute(
        "SELECT * FROM destinations WHERE LOWER(destination_city) = LOWER(?) LIMIT 1",
        (city,)
    ).fetchone()
    conn.close()

    if not row:
        return jsonify({"error": f"City '{city}' not found"}), 404

    d = dict(row)
    flight    = d["avg_flight_price"]           * travelers
    hotel     = d["avg_hotel_price_per_night"]  * nights
    food      = d["avg_daily_food_cost"]        * travelers * nights
    transport = d["local_transport_daily_cost"] * travelers * nights
    activity  = d["activity_avg_cost"]          * travelers
    total     = flight + hotel + food + transport + activity

    return jsonify({
        "city":        d["destination_city"],
        "currency":    d["currency"],
        "travelers":   travelers,
        "nights":      nights,
        "breakdown": {
            "flights":   round(flight, 2),
            "hotel":     round(hotel, 2),
            "food":      round(food, 2),
            "transport": round(transport, 2),
            "activity":  round(activity, 2),
        },
        "total":       round(total, 2),
        "per_person":  round(total / travelers, 2),
    })


@app.route("/api/compare")
def compare():
    """Compare all cities for given travelers and nights."""
    travelers = int(request.args.get("travelers", 2))
    nights    = int(request.args.get("nights", 7))

    conn = get_db()
    rows = conn.execute(
        "SELECT DISTINCT destination_city FROM destinations ORDER BY destination_city"
    ).fetchall()
    conn.close()

    results = []
    for row in rows:
        city = row["destination_city"]
        resp = app.test_client().get(f"/api/calculate?city={city}&travelers={travelers}&nights={nights}")
        import json
        data = json.loads(resp.data)
        if "error" not in data:
            results.append(data)

    results.sort(key=lambda x: x["total"])
    return jsonify(results)


# City management is handled by the developer only via destinations.csv + setup_db.py


if __name__ == "__main__":
    if not os.path.exists(DB_PATH):
        print("⚠️  Database not found! Run setup_db.py first.")
    else:
        print("✅ Roamify server starting...")
        print("🌍 Open your browser at: http://127.0.0.1:5000")
        app.run(debug=True)
