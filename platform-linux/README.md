# Platforma: Linux / Raspberry Pi 5 (opcija B)

Faza 6, posle stabilne opcije C. Ništa se ne radi dok C ne visi na zidu.

Okvirni plan:

- Raspberry Pi OS Lite (Trixie, 64-bit), `cage` + Chromium u kiosk modu, crna pozadina
- Web UI koji čita **isti** `config/` JSON i koristi **iste** MQTT teme kao ESP32-P4
- Mali daemon (Python) za LD2410/BH1750/BME280 i paljenje ekrana (`wlr-randr`)
- Za prodaju: read-only rootfs, custom image (pi-gen), kasnije eventualno Yocto + RAUC
