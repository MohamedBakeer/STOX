<p align="center"><img src="Branding/STOX.png" width="128" alt="STOX logo"></p>

# STOX — Intelligent Warehouse Automation

**Smart Tracking & Operations eXecution**

*Scan. Store. Control. | امسح. خزّن. تحكّم.*

STOX is an AIoT-powered smart warehouse automation system integrating IoT, computer vision, intelligent inventory management, and automated product scanning using Jetson Nano and ESP32.

## MVP | النموذج الأولي
A 200 × 100 cm exhibition table with four storage sections (A–D), one conveyor, a scanning station, a collection basket, a touchscreen and a receipt printer. Workers manually place goods in the assigned storage location.

محطة مصغرة تستورد الطلبيات من PDF/Excel، وتطابق الباركود والكميات، وتقيس المنتجات وتخصص مواقع التخزين وتصدر إيصالات الاستلام والإخراج. يؤكد العامل التخزين الفعلي قبل تحديث الرصيد المتاح.

## Repository map | هيكل المستودع
| Directory | Responsibility / المسؤولية |
|---|---|
| [Software](Software/) | Software developer — Python application on Jetson, UI, SQLite, orders, AI and hardware integration |
| [Firmware](Firmware/) | IoT developer — ESP32 C++ firmware, sensors and motors |
| [Hardware](Hardware/) | IoT developer — mechanical design, wiring, components and safety |
| [Documentation](Documentation/) | Both — architecture, serial protocol, MVP and testing |
| [Branding](Branding/) | Both — visual identity; software developer integrates assets |
| [Assets](Assets/) | Both — exhibition media and reference materials |

## Technology
Python, Flask, SQLite, HTML/CSS/JavaScript, Bootstrap, OpenCV, PySerial, OpenAI API; ESP32 C++ (Arduino framework); USB Serial / JSON.
Versions must be checked against the actual Jetson Nano OS and available RAM.

## Collaboration
Software and IoT can work independently using simulated hardware events and an agreed serial contract. Changes to the interface require joint review. Never commit credentials, actual supplier invoices or personal data.

Status: project skeleton only. No implementation or tested hardware yet.
