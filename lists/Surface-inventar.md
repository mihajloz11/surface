# Surface — šta već imam

| Količina | Dio | Uloga za Surface | Izvor |
| ---: | --- | --- | --- |
| 1 | ESP32, obični | Test senzora i Wi-Fi logike. | Potvrđeno u razgovoru. Tačna varijanta pločice nije zabilježena. |
| 1 | ESP32-S3, ESP32-S3-WROOM, 32 MB flash / 16 MB PSRAM | Razvoj firmwarea i test senzora na stolu. Odabrani ekran ima svoj ESP32-S3. | Malina314, porudžbina #39588, 1.890 RSD. |
| 1 | DHT11, modul za temperaturu i vlažnost | Senzor s projekta za umrežene sisteme. Za prvi prototip ga staviti uz otvor na ramu, dalje od toplote ploče. | Malina314, #39588, 450 RSD. |
| 1 | Waveshare HMMD mmWave, 24 GHz FMCW | Detekcija prisustva za buđenje ekrana. Prvo probati postojeći radar s predviđenim ramom i staklom. | Malina314, #39588, 349 RSD. |
| 1 | Protoboard MB-102, 165 × 54 mm, 830 rupa | Probno spajanje senzora i kontrolera. | Malina314, #39588, 290 RSD. |
| set | Jumper kablići | Spajanje senzora i ekrana na probnom stolu. | Potvrđeno u razgovoru. |
| 1 | USB-C kabl | Napajanje ekrana. Za flešovanje upotrijebiti kabl koji prenosi podatke. | Potvrđeno u razgovoru. |

Prodajna stranica koja se poklapa s memorijom i cijenom ESP32-S3 iz porudžbine navodi Waveshare ESP32-S3-DEV-KIT-N32R16V (WROOM-2). Provjeri oznaku na pločici prije odabira konfiguracije u firmwareu. [Malina314 — ESP32-S3 devkit](https://malina314.com/proizvod/esp32-s3-dev-kit-n32r16v/)

Radar iz porudžbine odgovara opisu Waveshare HMMD modula sa čipom S3KM1110. Napaja se sa 3,3 V (raspon 3,0–3,6 V), a izlaz OT2 signalizira prisustvo. Prije spajanja provjeri raspored pinova na modulu i na kablu. [Malina314 — HMMD](https://malina314.com/proizvod/human-micro-motion-detection/) · [Waveshare — HMMD](https://www.waveshare.com/wiki/HMMD_mmWave_Sensor)

Potvrda porudžbine je od 12. maja 2026. [Malina314 #39588 u Gmailu](https://mail.google.com/mail/u/0/#all/19e1bcb92dd97a01)
