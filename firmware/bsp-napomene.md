# BSP napomene po pločama

## Waveshare ESP32-S3-LCD-7 (bez touch-a): osnovna linija, prva ploča

Kupuje se u Malini314 (Beograd). Wiki: [ESP32-S3-Touch-LCD-7](https://www.waveshare.com/wiki/ESP32-S3-Touch-LCD-7). Pinovi nisu provjereni na fizičkoj ploči.

| Stavka | Vrijednost / napomena |
|---|---|
| Ekran | 7" IPS 800×480, ~345 nita, RGB interfejs |
| Memorija | 8 MB PSRAM, 8 ili 16 MB flash (wiki kontradiktoran, provjeriti `esptool flash_id`) |
| Reset, backlight (EXIO2), ostalo | preko **CH422G** I/O expandera na I²C-u |
| Backlight | **samo on/off**, nema PWM zatamnjenja |
| Prisustvo | Waveshare HMMD mmWave (S3KM1110, 24 GHz): OUT pin na GPIO sa sensor/ADC (PH2.0) headera kao digitalni ulaz |
| Podešavanje radara | jednom preko UART-a eksternim USB-TTL-om; UART ploče ostaje za log |
| I²C | SHT31 (0x44) + BH1750 (0x23) na I²C headeru, dijele bus sa CH422G (bez sudara adresa) |

Posljedice za firmware:
- BSP mora imati CH422G drajver prije inicijalizacije panela (reset i backlight idu kroz njega). Ako I²C bus "zaglavi", ekran ne može ni da se upali: I²C greške moraju imati recovery (bus clear + reinit).
- Zatamnjenje nije hardversko: radar gasi ekran, a kad je upaljen, UI noću (po BH1750 i satu) spušta svjetlinu teksta (siva umjesto bijele). Pozadina ostaje #000, pa siva ne pravi pravougaonik.
- Sve iz sekcije o stabilnosti RGB slike ispod važi i ovdje (bounce buffer, PCLK, cache 64B, XIP iz PSRAM-a).

## Guition ESP32-8048S070 (ESP32-S3, 7" 800×480 RGB): rezerva

Izvor: hardver nit + [Espressif LCD FAQ](https://docs.espressif.com/projects/esp-faq/en/latest/software-framework/peripherals/lcd.html).

### Pinovi
| Funkcija | Pin | Napomena |
|---|---|---|
| Backlight | GPIO2 (PWM, LEDC) | gašenje kad nema nikoga, BH1750 za noćno zatamnjenje |
| LD2410C | OUT na GPIO17 (UART1 na 17/18 samo za debug) | ne na P1/UART0, vidi ispod |
| I²C (SHT31, BH1750) | GPIO19 / GPIO20 | dijeli se sa USB D-/D+ |

4,3" i 7" varijante imaju različite pinove, a revizije v1.1 i v1.3 traže različit init panela. BSP mora imati izbor revizije u Kconfig-u.

### Rješenje za UART0 / USB konflikt (nije provjereno na ploči)
Po [espboards pinoutu](https://espboards.dev/esp32/cyd-esp32-8048s070/) nijedan pin nije potpuno slobodan:
- P4/P5: GPIO17, GPIO18 (idu i ka I2S pojačalu za zvučnik, koji ne koristimo)
- P2: GPIO11/12/13 (SD kartica, ne koristimo)

Plan:
1. **Primarno:** LD2410C podešen jednom preko Bluetooth-a (HLKRadarTool), firmware čita samo njegov **OUT pin** (digitalno prisustvo) na GPIO17. Najmanje koda, nema UART parsiranja.
2. Za debug energije po gate-ovima: UART1 preko GPIO matrice na GPIO17/18 (ili GPIO11/12 ako pojačalo opterećuje liniju).
3. UART0 (43/44) ostaje za CH340 log i flash, I²C na 19/20.

Bring-up: izmjeriti da li I2S pojačalo vuče GPIO17/18 (pull, ulazna impedansa).

### Stabilnost slike (RGB panel "pliva" uz Wi-Fi / flash)
- bounce buffer u `esp_lcd_rgb_panel`
- `CONFIG_ESP32S3_DATA_CACHE_LINE_64B=y`
- PCLK ~12–16 MHz
- CPU 240 MHz, `CONFIG_FREERTOS_HZ=1000`
- `CONFIG_SPIRAM_FETCH_INSTRUCTIONS=y`, `CONFIG_SPIRAM_RODATA=y` (XIP iz PSRAM-a)
- bez upisa u flash (NVS, OTA) dok se crta. Ako ne pomogne: spustiti PCLK oko flash operacija.

Ovo ide u `sdkconfig.defaults` BSP-a za S3 od prvog dana, i testira se u fazi 2 (Wi-Fi + crtanje istovremeno).

## Elecrow CrowPanel Advance 10.1" ESP32-P4: premium

- MIPI DSI, 1024×600, HW JPEG, Wi-Fi preko ESP32-C6 (`esp_hosted`)
- 7" P4 wiki: drajver EK79007, backlight PWM GPIO31. Za 10.1" provjeriti.
