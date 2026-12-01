# STOX Software — Touchscreen prototype

**Owner:** Software Developer. Coordinate physical interfaces with the IoT developer.

This initial Flask application includes Arabic/English RTL/LTR touch UI, dashboard, inbound/outbound demo, inventory, warehouse map, simulated conveyor control and device/sensor settings. It does not send hardware commands.

## Run on Windows or Linux (development)
From the repository:
```sh
cd Software
python -m venv .venv
```
Activate the environment: Windows PowerShell: `.venv\Scripts\Activate.ps1`; Linux: `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000. For the exhibition, use the browser fullscreen button or configure Chromium kiosk after Jetson validation.

Use Python 3.8+ for this development prototype; check exact Flask and Python support before deployment. JetPack 4 / Ubuntu 18.04 is legacy and is not validated. Do not expose this development server to a public network.

## Current scope
- Settings are saved in local SQLite (stox.sqlite3, ignored by Git).
- Demonstration stock is in browser memory only, reset on refresh. Four sections have illustrative capacity of five units each.
- File selection previews the filename only; PDF/Excel extraction and OpenAI integration are not implemented.
- GPIO/I²C assignments are intentionally blank; baud rate and calibration parameters are proposals.
- All device tests, readings, calibration and conveyor commands are simulations. Real camera, serial, printer and firmware integration are pending.
- The UI is offline-first with standalone HTML/CSS/JS. Bootstrap 5.3.3 CSS (RTL and LTR) and its MIT license are vendored locally. Tajawal can be vendored later; system fonts are the current fallback. No external CDN dependency.

## Integration next
Agree serial message contracts, real sensor model/pin mapping, fail-safe motor behavior, and actual storage workflow with IoT developer. Add one hardware service owning the serial port; validate on Jetson before enabling any real motion. A physical emergency stop is mandatory and independent of this application.
