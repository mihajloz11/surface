# BSP napomene po pločama

## Guition ESP32-8048S070 (ESP32-S3, 7" 800×480 RGB): osnovna linija

Izvor: hardver nit + [Espressif LCD FAQ](https://docs.espressif.com/projects/esp-faq/en/latest/software-framework/peripherals/lcd.html).

### Pinovi
| Funkcija | Pin | Napomena |
|---|---|---|
| Backlight | GPIO2 (PWM, LEDC) | gašenje kad nema nikoga, BH1750 za noćno zatamnjenje |
| LD2410C | P1 konektor: GPIO43 (TX) / GPIO44 (RX) | to je UART0 (vidi rizik ispod) |
| I²C (SHT31, BH1750) | GPIO19 / GPIO20 | dijeli se sa USB D-/D+ |

4,3" i 7" varijante imaju različite pinove, a revizije v1.1 i v1.3 traže različit init panela. BSP mora imati izbor revizije u Kconfig-u.

### Rizik: UART0 i USB su oba zauzeti
- GPIO43/44 su UART0, preko kog ide i flash/log (CH340 na ploči). LD2410C na istim linijama znači da se log i senzor sudaraju, a flashing može smetati senzoru.
- GPIO19/20 su USB-Serial-JTAG. Kad tu radi I²C, nema ni USB konzole.
- Prijedlog: log isključen ili preusmjeren u produkciji (`CONFIG_ESP_CONSOLE_NONE` ili samo greške), LD2410C na UART1 preko GPIO matrice na drugi slobodan pin ako ga ploča izvodi. Provjeriti na ploči prije nego što se sve zalemi.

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
