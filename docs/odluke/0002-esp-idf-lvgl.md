# 0002: Firmware na ESP-IDF + LVGL

**Status:** prijedlog

## Opcije

| Opcija | Za | Protiv |
|---|---|---|
| **ESP-IDF + LVGL (native C)** | puna kontrola, sopstveni provisioning, OTA i config stranica, radi bez Home Assistanta, Elecrow primjeri su u IDF-u | najviše koda |
| ESPHome + LVGL komponenta | YAML, brz start, odlična HA integracija, P4 i MIPI DSI podržani od 2025 | kupac bez Home Assistanta nema šta da radi s tim, UI i logika ograničeni YAML-om, teže je napraviti "proizvod" |
| openHASP | gotov HA panel, ima smart mirror primjer | vezan za HA, ESP32-P4 podrška nije sigurna |
| Arduino + LVGL | poznato | sakriva IDF, lošije za OTA/particije i ozbiljan produkt |

## Odluka
ESP-IDF v5.5.x + LVGL preko `esp_lvgl_port`. ESPHome eventualno kao jednovečernji test da li ekran i senzor rade kroz staklo, ali ne kao osnova.

## Posljedice
- Fontovi: ugrađeni Montserrat nema č ć š ž đ. Treba generisati font sa `lv_font_conv` (Basic Latin + Latin Extended-A, U+0110/U+0111 za Đ/đ).
- Wi-Fi ide preko ESP32-C6 (`esp_wifi_remote` + `esp_hosted`), treba ga podesiti posebno.
- BSP sloj (ekran, backlight, pinovi) izdvojen, da rezervna ploča (Waveshare / Function-EV) ili S3 verzija CrowPanela bude samo novi BSP.
