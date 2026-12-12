# Arhitektura softvera (opcija C, ESP32-P4)

```
            ┌──────────────── ESP32-P4 (FreeRTOS, ESP-IDF 5.5.x) ────────────────┐
 LD2410C ──UART──► presence_task ─┐                                               │
 SHT31  ──I²C───► env_task ───────┤        ┌──────────► ui (LVGL) ──► MIPI DSI ──► 10.1" ekran
 BH1750 ──I²C───► env_task ───────┼──► state store ───┤                             │
                                  │   (event bus)     ├──────────► backlight (PWM GPIO31)
 SNTP / MET Norway / ICS ─► net_fetch_task ┘          ├──────────► mqtt client (opciono)
                                                      └──────────► http server (config sa telefona)
 config (JSON u NVS/LittleFS) ◄──── http server / mqtt config/set
            └── Wi-Fi preko ESP32-C6 (esp_wifi_remote + esp_hosted) ──────────────┘
```

## Komponente (ESP-IDF `components/`)

| Komponenta | Odgovornost |
|---|---|
| `bsp_*` | ekran, backlight, I/O expander, pinovi. Jedino mjesto vezano za ploču: `bsp_waveshare_s3_lcd7` (prva), `bsp_guition_8048s070` (rezerva), `bsp_crowpanel_p4` (premium). Vidi [bsp-napomene.md](../../firmware/bsp-napomene.md). |
| `mirror_config` | učitavanje, validacija i čuvanje JSON configa, default vrijednosti |
| `mirror_state` | centralno stanje + event bus (`esp_event`), taskovi ne pričaju direktno jedni s drugima |
| `sensors` | mmWave prisustvo (OUT pin, opciono UART), SHT31, BH1750 |
| `net` | Wi-Fi, provisioning (SoftAP + QR na ekranu), SNTP, HTTPS klijent |
| `providers` | prognoza (MET Norway), kalendar (ICS streaming parser), keš poslednjih podataka |
| `ui` | LVGL ekrani i widgeti, raspored po regionima iz configa |
| `web_config` | `esp_http_server` + statička stranica za podešavanje sa telefona |
| `mqtt_bridge` | opciono, teme iz [ADR 0003](../odluke/0003-zajednicki-config-i-mqtt.md) |
| `ota` | `esp_https_ota`, dvije OTA particije, rollback ako novi firmware ne javi "OK" |

## Pravila

- UI pozadina uvijek `#000000`, bez sivih površina (vidi [staklo-i-ekran.md](../hardver/staklo-i-ekran.md)).
- Sve mrežno je keširano: ako padne internet, ogledalo prikazuje poslednje podatke sa oznakom starosti, ne prazan ekran.
- LVGL pozivi samo iz LVGL taska (preko `lvgl_port_lock`).
- Watchdog na svim taskovima, cilj 7 dana rada bez restarta prije nego što ide kupcu.
