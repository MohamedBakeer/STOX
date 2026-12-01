"""STOX touchscreen prototype. Simulation only; no hardware commands."""
import json
import sqlite3
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_from_directory

ROOT = Path(__file__).resolve().parent
app = Flask(__name__)
DB = ROOT / "stox.sqlite3"
DEFAULTS = {
    "port": "", "baud": 115200, "timeout_ms": 1500, "camera": 0,
    "printer": "", "language": "ar", "sensors": [
        {"id":"entry","name":"Entry IR","kind":"IR","enabled":True,"pin":"","offset":0,"scale":1,"unit":"state","threshold":0},
        {"id":"exit","name":"Exit IR","kind":"IR","enabled":True,"pin":"","offset":0,"scale":1,"unit":"state","threshold":0},
        {"id":"weight","name":"HX711 / Load cell","kind":"Weight","enabled":True,"pin":"","offset":0,"scale":1,"unit":"g","threshold":1000},
        {"id":"length","name":"Length / ToF","kind":"Distance","enabled":True,"pin":"","offset":0,"scale":1,"unit":"cm","threshold":30},
        {"id":"width","name":"Width / ToF","kind":"Distance","enabled":True,"pin":"","offset":0,"scale":1,"unit":"cm","threshold":30},
        {"id":"height","name":"Height / ToF","kind":"Distance","enabled":True,"pin":"","offset":0,"scale":1,"unit":"cm","threshold":30},
        {"id":"basket","name":"Basket sensor","kind":"IR","enabled":True,"pin":"","offset":0,"scale":1,"unit":"state","threshold":0},
        {"id":"motor","name":"Conveyor driver","kind":"Motor","enabled":True,"pin":"","offset":0,"scale":1,"unit":"%","threshold":40}
    ]
}

def connect():
    db = sqlite3.connect(str(DB))
    db.execute("CREATE TABLE IF NOT EXISTS settings (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)")
    db.execute("INSERT OR IGNORE INTO settings VALUES (1, ?)", (json.dumps(DEFAULTS),))
    db.commit()
    return db

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/branding/<path:name>")
def branding(name):
    return send_from_directory(str(ROOT.parent / "Branding"), name)

@app.route("/api/settings", methods=["GET","PUT"])
def settings():
    db = connect()
    try:
        if request.method == "GET":
            return jsonify(json.loads(db.execute("SELECT payload FROM settings WHERE id=1").fetchone()[0]))
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="Invalid settings"), 400
        try:
            if data["baud"] not in (9600, 19200, 38400, 57600, 115200, 230400):
                raise ValueError()
            if not 100 <= int(data["timeout_ms"]) <= 10000 or not 0 <= int(data["camera"]) <= 16:
                raise ValueError()
            if data["language"] not in ("ar","en"):
                raise ValueError()
            for key in ("port","printer"):
                if not isinstance(data[key], str) or len(data[key]) > 128:
                    raise ValueError()
            if not isinstance(data["sensors"], list) or [s["id"] for s in data["sensors"]] != [s["id"] for s in DEFAULTS["sensors"]]:
                raise ValueError()
            for sensor in data["sensors"]:
                import math
                if not isinstance(sensor["enabled"], bool) or not isinstance(sensor["pin"], str) or len(sensor["pin"]) > 64:
                    raise ValueError()
                if not all(math.isfinite(float(sensor[k])) for k in ("offset","scale","threshold")) or float(sensor["scale"]) == 0:
                    raise ValueError()
                if not 0 <= float(sensor["threshold"]) <= 1000000:
                    raise ValueError()
        except (KeyError, TypeError, ValueError, OverflowError):
            return jsonify(error="Invalid settings values"), 400
        db.execute("UPDATE settings SET payload=? WHERE id=1", (json.dumps(data),))
        db.commit()
        return jsonify(saved=True, mode="simulation")
    finally:
        db.close()

@app.route("/api/system")
def system():
    return jsonify(mode="simulation", hardware_connected=False, jetson="not_verified", esp32="not_connected", camera="not_connected", printer="not_connected")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
