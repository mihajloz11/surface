# Postojeći projekti i proizvodi

## Open source

| Projekat | Platforma | Šta uzimamo | Zašto ne koristimo direktno |
|---|---|---|---|
| [MagicMirror²](https://github.com/MagicMirrorOrg/MagicMirror) (MIT, v2.3x u 2025/26) | Node + Electron na Pi-ju | raspored po regionima, ideja modula, šta korisnici najviše koriste (sat, prognoza, kalendar, vijesti) | ne radi na ESP32. Za B moguć, ali config kroz JS fajl nije za kupca |
| [ESPHome LVGL + MIPI DSI](https://next.esphome.io/components/display/mipi_dsi/) | ESP32-P4 | brz test hardvera, HA integracija | vezan za Home Assistant, vidi [ADR 0002](../odluke/0002-esp-idf-lvgl.md) |
| [openHASP smart mirror (7" ESP32)](https://community.home-assistant.io/t/smart-mirror-with-ha-openhasp-a-7-display-powered-by-esp32/696095) | ESP32 + HA | dokaz da 7" ESP32 ogledalo radi i izgleda dobro | potpuno zavisi od HA |
| [ESP32-P4 Round Weather Clock (Elektor)](https://www.elektormagazine.com/labs/round-weather-clock-a-touchscreen-weather-station-powered-by-the-esp32-p4) | ESP32-P4 + LVGL | primjer prognoze + LVGL na P4 | drugi ekran, nije ogledalo |
| [ESP32 smart mirror (HA forum)](https://community.home-assistant.io/t/smart-mirror-with-esp32-and-tft-display/557780) | ESP32 + TFT | ideje za raspored na malom ekranu | mali SPI ekran |
| [Elecrow CrowPanel P4 lekcije](https://www.elecrow.com/wiki/7inch_P4_IDF_17_Lesson_Course_Guide.html) | ESP-IDF | BSP, ekran, backlight, LVGL setup | primjeri, ne arhitektura |
| [ESP32-P4 DSI Support Hub](https://github.com/embenix/ESP32-P4-DSI-Support-Hub) | ESP-IDF | spisak podržanih DSI panela | referenca |
| [Adafruit PyPortal smart mirror](https://learn.adafruit.com/smart-mirror-with-pyportal/overview) | CircuitPython | najjednostavniji primjer malog ogledala | hobi nivo |

## Komercijalno

Gotova "smart mirror" ogledala (kupatilska, fitnes, TV-ogledala) prodaju se uglavnom od nekoliko stotina do preko hiljadu eura, a jeftini AliExpress modeli imaju samo sat i temperaturu. Detaljna analiza cijena je dio biznis faze, nije rađena sada.

Postoje i SaaS kontrolne table za ekrane (npr. DAKboard) koje rade na Pi-ju. Za nas su relevantne samo kao inspiracija za izgled.

## Zaključak
Ne postoji gotov open source projekat koji radi ESP32-P4 ogledalo kao samostalan proizvod (bez Home Assistanta, sa podešavanjem sa telefona). To je i rupa koju popunjavamo i razlog zašto pišemo svoj firmware.
