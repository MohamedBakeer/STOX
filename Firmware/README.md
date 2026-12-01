# Firmware — البرمجيات المضمنة

**Owner / المسؤول:** IoT Developer (مبرمج إنترنت الأشياء).

ESP32 firmware in C++ using the Arduino framework. Controls conveyor motor driver, presence sensors, weighing and dimension sensors. Exchanges newline-delimited JSON over USB Serial with Jetson.

- Read and calibrate sensors; manage motor state and report errors.
- Implement safe stop on communication timeout, jam or sensor failure.
- A physical emergency-stop circuit must cut hazardous motion independently of software.
- Never restart automatically after emergency stop or power recovery.
- Maintain pin assignments and firmware build instructions here.

The software developer consumes the agreed protocol; no stock or database logic belongs in firmware.
