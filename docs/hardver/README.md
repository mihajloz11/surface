# Hardver — ranije konfiguracije

Za prvi prototip važi [aktuelni plan za Waveshare 7″, HMMD, DHT11 i ogledalo 50 × 70 cm](../plan/Surface-plan-kupovine.md). Ovaj dokument čuva ranije CrowPanel i Raspberry Pi varijante.

Ranija konfiguracija C za kompaktno ogledalo. Dijelovi su birani tako da senzori, staklo (isti materijal) i način povezivanja pređu na opciju B bez bacanja.

Poređenje svih opcija: [konfiguracije.md](konfiguracije.md). Optika i zašto UI mora biti crn: [staklo-i-ekran.md](staklo-i-ekran.md).

## Spisak za kupovinu (opcija C)

| Dio | Izbor | Interfejs | Cijena okvirno |
|---|---|---|---|
| Kontroler + ekran | Elecrow CrowPanel Advance 7" ESP32-P4 (1024×600, IPS, ~400 nita, Wi-Fi 6 preko ESP32-C6) | MIPI DSI interno | $45.90 + dostava/PDV, ~55–65 € |
| Prisustvo | HLK-LD2410C mmWave | UART | 3–5 € |
| Temperatura / vlaga | SHT31 | I²C | 3–5 € |
| Svjetlina sobe | BH1750 | I²C | ~2 € |
| Staklo | pirolitičko polupropusno 5 mm, ~30×40 cm | | **upit kod staklorezca** |
| Zatamnjenje poleđine | mat crna folija ili boja, osim prozora za ekran | | ~5 € |
| Napajanje | 5 V / 2 A USB-C | | 5–8 € |
| Okvir | drvo ili 3D print | | 10–20 € |

**Ukupno ~90–120 €.** Cijena stakla je procjena, nije provjerena.

**Budžet:** gornja granica za prvi prototip 150 €, cilj do 100 €. Raspberry Pi (B) zato ne ulazi u prvi prototip.

**Staklo sa ramom:** ako je gotovo polupropusno ogledalo sa okvirom jeftinije od stakla + posebnog okvira, uzima se gotovo. Uslov: da se poleđina može otvoriti i da ima mjesta za ploču (~2 cm dubine) i kabl.

Rezerve ako CrowPanel nije dostupan: Waveshare ESP32-P4-WIFI6 7" (~$80–90) ili Espressif ESP32-P4-Function-EV (~$55). Obje su ESP32-P4, pa firmware ostaje isti osim BSP sloja.

## Poznati detalji ploče (iz Elecrow wiki-ja)

- ESP-IDF **v5.5.4+** po Elecrow uputstvu
- LCD drajver **EK79007**, 1024×600 RGB565 preko MIPI DSI
- Pozadinsko svjetlo: **PWM na GPIO31** (ovim gasimo ekran kad nema nikoga)
- LVGL preko `lvgl` + `esp_lvgl_port` managed komponenti
- Wi-Fi ide preko ESP32-C6 koprocesora (`esp_hosted` / `esp_wifi_remote`). U Elecrow lekciji za ekran to nije pokriveno, treba provjeriti u Wi-Fi lekciji.
- Izvor: [Elecrow P4 IDF 07 Turn on the Screen](https://www.elecrow.com/wiki/P4_IDF_07_Turn_on_the_Screen.html), [kurs PDF](https://www.elecrow.com/download/product/DHE04107D/Advance_HMI_P4_7inch_Course_V1.1.pdf)

## Veća CrowPanel varijanta iz ranijeg plana

1024×600 IPS, ~400 nita, ESP32-C6 (Wi-Fi 6), na lageru, $53.90–60.45. Vidljiva zona ~222×130 mm. Za firmware ništa se ne mijenja u odnosu na 7" P4 (ista rezolucija, MIPI DSI, HW JPEG), samo BSP pinovi i backlight treba provjeriti u Elecrow wiki-ju za 10.1" model. Staklo onda mora biti veće od 30×40 cm.

## Razmatrano ranije: ESP32-S3 umjesto P4 (zbog budžeta)

Hardver nit predlaže **Elecrow CrowPanel Advance 7.0 ESP32-S3** ($36.90): ESP32-S3-WROOM-1-N16R8 (16MB flash, 8MB PSRAM), IPS 800×480 RGB panel, ~400 nita, ugrađen mikrofon, UART0/UART1/I²C konektori. Nije još odlučeno.

Šta to mijenja u firmware-u:
- Arhitektura ostaje ista (ESP-IDF + LVGL), mijenja se samo BSP (`bsp_crowpanel_s3`).
- Nema HW JPEG dekodera: Spotify omot skidati u malom formatu (64–300 px).
- RGB panel + Wi-Fi/TLS u PSRAM-u traži bounce buffer, inače slika "drifta".
- Manja rezolucija (800×480) znači gušći raspored widgeta.
- Wi-Fi je na samom čipu, nema C6 koprocesora (jednostavnije).

Senzori se mogu dizati odmah na postojećim ESP32 / ESP32-S3 devkitovima dok panel ne stigne.

## Otvoreno

- [ ] Cijena pirolitičkog stakla 5 mm za 30×40 i 60×90 cm (Srbija)
- [ ] Koji GPIO/Crowtail port ide za UART (LD2410C) i I²C (SHT31 + BH1750). Popuniti u `hardware/sema/` kad ploča stigne.
- [ ] Veličina flash-a i PSRAM-a na ploči (bitno za OTA particije)
- [ ] Da li LD2410C vidi kroz 5 mm stakla + premaz (test prije lijepljenja)
