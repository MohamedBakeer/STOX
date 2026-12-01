# Software — البرمجيات

**Owner / المسؤول:** Software Developer (أنت).

Python application running on Jetson Nano 2GB. Flask web UI, SQLite inventory, order import (PDF/Excel), document AI, barcode matching, storage allocation, receipts, inbound/outbound and inventory reports.

- Own application code, UI, database, configuration and business rules.
- Own the Jetson-side serial adapter and simulation mode; agree hardware events with IoT developer.
- Keep hardware access in one service/worker. Do not open the serial port separately from each web request.
- Use actual confirmed movements, unique scan IDs and database transactions to prevent duplicate stock updates.
- Validate package versions on Jetson before implementation.

لا يبرمج هذا القسم ESP32 أو دوائر المحركات؛ التكامل مع Firmware بالتنسيق مع زميل IoT.
