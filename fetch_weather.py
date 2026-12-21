import sqlite3
import requests

URL = "https://api.open-meteo.com/v1/forecast"
PARAMS = {
    "latitude": 32.78,      # Dallas. Change to your city.
    "longitude": -96.80,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "temperature_unit": "fahrenheit",
    "timezone": "America/Chicago",   # so timestamps are local time, not UTC
}

def fetch():
    r = requests.get(URL, params=PARAMS, timeout=30)
    r.raise_for_status()
    return r.json()["current"]

def save(cur):
    conn = sqlite3.connect("weather.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            time TEXT PRIMARY KEY,
            temperature_f REAL,
            humidity INTEGER,
            wind_speed REAL
        )""")
    conn.execute(
        "INSERT OR IGNORE INTO readings VALUES (?, ?, ?, ?)",
        (cur["time"], cur["temperature_2m"],
         cur["relative_humidity_2m"], cur["wind_speed_10m"]),
    )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    reading = fetch()
    save(reading)
    print("Saved:", reading)