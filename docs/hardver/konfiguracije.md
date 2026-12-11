# Konfiguracije A / B / C

| | A. Brzi prototip | B. Proizvod v1 | **C. ESP32-P4 (izabrano za start)** |
|---|---|---|---|
| Ogledalo | obično staklo + ogledalska folija | pirolitičko 5 mm | pirolitičko 5 mm, 50×70 cm |
| Ekran | polovni monitor | 24" IPS 1080p, ≥250 nita | 10.1" 1024×600 MIPI DSI u kompletu |
| Kontroler | Pi 5 1GB / Pi 4 | Raspberry Pi 5 2GB | ESP32-P4 (CrowPanel) |
| Senzori | LD2410 | LD2410 + BH1750 + BME280 | LD2410C + SHT31 + BH1750 |
| Softver | Linux + browser | Linux + browser kiosk | ESP-IDF + LVGL, bez Linuxa |
| Budžet | ~80–120 € | ~180–250 € | ~90–120 € (sa staklom) |
| Mana | ne izgleda kao proizvod, kasnije se sve kupuje ponovo | najskuplji start | mali ekran, ograničen UI |

## Zašto C prvo

- Najjeftiniji ulaz sa staklom koje izgleda kao gotov proizvod.
- Instant boot, nema SD kartice koja puca pri nestanku struje, mala potrošnja.
- Embedded firmware je ono što radim svaki dan, pa je brzina razvoja realna.

## Zašto B kasnije

- Veliki ekran je ono što kupci očekuju od "pametnog ogledala".
- Isti senzori, isti config i MQTT format (vidi [ADR 0003](../odluke/0003-zajednicki-config-i-mqtt.md)), pa se B pravi kao druga platforma, ne novi projekat.

## Cijene Raspberry Pi-ja (bitno za B)

RAM kriza je 2026. digla cijene: Pi 5 2GB $77.50, Pi 4 2GB $67.50 (od 1.10.2026), Pi 5 1GB $45, Pi 5 4GB ≥$105. Izvori: [omgubuntu](https://www.omgubuntu.co.uk/2026/10/raspberry-pi-2gb-costs-how-much-now/amp), [notebookcheck](https://www.notebookcheck.net/Raspberry-Pi-confirms-new-pricing-for-popular-single-board-computers.1264226.0.html).
