# STOX touchscreen MVP

Target: 200 × 100 cm exhibition prototype, Jetson Nano 2GB touchscreen and ESP32. Arabic default, English toggle, touch-sized controls, high-contrast navy/blue brand. Designed for landscape screens with responsive fallback.

Screens: overview; inbound; outbound; inventory; warehouse A–D; robot controls/log; hardware settings.

Settings cover Jetson host status, ESP32 serial port/baud/timeout, camera index, printer destination, entry and exit presence sensors, HX711 scale, length/width/height ToF, basket sensor and conveyor driver. Each proposed device has enable, pin/address, offset, scale and threshold, and clearly labeled simulated test/zero. The final hardware bill of materials, pin mapping and calibration formula require IoT approval.

Software developer owns UI, settings persistence and the eventual hardware service. IoT developer owns firmware, wiring, calibration and independent physical safety. This commit intentionally implements UI simulation only; no physical command path exists.
