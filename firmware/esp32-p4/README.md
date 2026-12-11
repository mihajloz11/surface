# Firmware: ESP32-P4 (opcija C)

Još nema koda. Kreće u fazi 1 iz [plana](../../docs/softver/plan-faza.md), arhitektura je u [arhitektura.md](../../docs/softver/arhitektura.md).

## Planirani stack

- ESP-IDF **v5.5.4+** (minimum po Elecrow uputstvu)
- LVGL preko `esp_lvgl_port` (managed component)
- Wi-Fi: `esp_wifi_remote` + `esp_hosted` (ESP32-C6 koprocesor)
- `esp_http_server`, `esp_https_ota`, `mqtt`, `cJSON`

## Planirana struktura

```
firmware/esp32-p4/
  CMakeLists.txt
  sdkconfig.defaults
  partitions.csv          nvs, otadata, ota_0, ota_1, storage (LittleFS)
  main/                   app_main: init redoslijed, ništa logike
  components/
    bsp_crowpanel_p4/     ekran, backlight PWM, pinovi (EK79007 i GPIO31 su iz 7" wiki-ja, za 10.1" provjeriti)
    mirror_config/
    mirror_state/
    sensors/              ld2410c, sht31, bh1750
    net/
    providers/            met_no, ics
    ui/                   LVGL + fontovi sa č ć š ž đ
    web_config/
    mqtt_bridge/
    ota/
  sim/                    LVGL SDL simulator za laptop (isti ui/ kod)
```

## Build (kad bude koda)

```bash
. $IDF_PATH/export.sh
idf.py set-target esp32p4
idf.py build flash monitor
```
