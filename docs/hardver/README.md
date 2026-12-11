# Hardver

> **Novo (11.12. uveče):** cilj je najniža cijena po komadu za prodaju. Prijedlog je da osnovna linija bude **ESP32-S3 7" (Guition ESP32-8048S070, ~25–40 €)**, a 10.1" P4 ostaje za premium/veća ogledala. Vidi [jeftina-linija.md](jeftina-linija.md) i [ADR 0007](../odluke/0007-jeftina-linija-s3-7.md).

**Izabrano (11.12.2026):** ogledalo 50×70 cm za sobu, **pirolitičko polupropusno staklo**, ekran u zoni iza stakla preko **Elecrow CrowPanel Advance 10.1" ESP32-P4**, drveni ram radi stolar i u njemu je elektronika. Odluka: [ADR 0006](../odluke/0006-10-inch-p4-i-pirolitičko-staklo.md).

Vizuelno poređenje varijanti sa pravim fotkama: [stranica sa varijantama](https://claude.ai/artifact/F437SXiiUwhy7mNwgqTMeg). Optika: [staklo-i-ekran.md](staklo-i-ekran.md). Upit za staklo: [upit-staklorezac.md](upit-staklorezac.md). **Kompletan BOM sa sitnicama, carinom i poređenjem prodavaca: [bom.md](bom.md).**

## Spisak za naručivanje

| Dio | Izbor | Gdje | Cijena okvirno |
|---|---|---|---|
| Kontroler + ekran | CrowPanel Advance 10.1" ESP32-P4, 1024×600 IPS, 400 nita, Wi-Fi 6 (C6) | [Elecrow](https://www.elecrow.com/crowpanel-advanced-10-1inch-esp32-p4-hmi-ai-display-1024x600-ips-touch-screen-wifi-6.html) | $53.90–60.45 + dostava/PDV, ~65–75 € |
| Prisustvo | HLK-LD2410C mmWave (UART), 2 kom | AliExpress ili [TME RS](https://www.tme.eu/rs/en/katalog/sensor-modules_113690/) | 3–5 € |
| Temperatura / vlaga | SHT31 modul (I²C) | AliExpress / TME | 3–5 € |
| Svjetlina sobe | BH1750 modul (I²C) | AliExpress / TME | ~2 € |
| Kablovi | Crowtail/HY2.0-4P kablovi za UART i I²C portove ploče | Elecrow (dodatak uz ploču) | ~3 € |
| Napajanje | 5 V / 3 A USB-C + ugaoni kabl 2 m | lokalno | 12–18 € |
| Staklo | pirolitičko polupropusno 5 mm, 50×70, brušene ivice | staklorezac, vidi [upit](upit-staklorezac.md) | **čeka ponudu** |
| Zatamnjenje | mat crna folija ili boja na poleđini, osim prozora ekrana | lokalno | ~5 € |
| Ram | drvo, falc ≥35 mm, skidiva zadnja ploča | stolar | posebno |

**Ploča je sama preko 50 €, pa ide ~32% carina + PDV.** Sa svim sitnicama elektronika izlazi ~135 €, a staklo i ram su posebno. Detalji su u [bom.md](bom.md).

## Za stolara

- Falc iza stakla dubok **≥35 mm** (ekran + ploča + kablovi).
- Zadnja ploča na šrafove, da se može skinuti.
- Ventilacioni prorezi gore i dolje, otvor za kabl napajanja dolje.
- Nosač koji pritiska ekran **direktno uz staklo** (pjena), bez razmaka, inače se vidi dupla slika i curi svjetlo.
- LD2410C iza drvenog dijela rama, ne iza stakla sa premazom.
- BH1750: otvor ~5 mm na prednjoj strani rama. SHT31: kod donjeg proreza, dalje od ploče.
- Staklo 50×70×5 mm je teško ~4,4 kg.

## Poznati detalji ploče (iz Elecrow wiki-ja)

- ESP-IDF **v5.5.4+** po Elecrow uputstvu
- LCD drajver **EK79007**, 1024×600 RGB565 preko MIPI DSI
- Pozadinsko svjetlo: **PWM na GPIO31** (ovim gasimo ekran kad nema nikoga)
- LVGL preko `lvgl` + `esp_lvgl_port` managed komponenti
- Wi-Fi ide preko ESP32-C6 koprocesora (`esp_hosted` / `esp_wifi_remote`). U Elecrow lekciji za ekran to nije pokriveno, treba provjeriti u Wi-Fi lekciji.
- Izvor: [Elecrow P4 IDF 07 Turn on the Screen](https://www.elecrow.com/wiki/P4_IDF_07_Turn_on_the_Screen.html), [kurs PDF](https://www.elecrow.com/download/product/DHE04107D/Advance_HMI_P4_7inch_Course_V1.1.pdf)

## Detalji 10.1" ploče

1024×600 IPS, ~400 nita, ESP32-C6 (Wi-Fi 6), na lageru, $53.90–60.45. Vidljiva zona ~222×130 mm. Za firmware ništa se ne mijenja u odnosu na 7" P4 (ista rezolucija, MIPI DSI, HW JPEG), samo BSP pinovi i backlight treba provjeriti u Elecrow wiki-ju za 10.1" model. Za mehaniku: dimenzije ploče i položaj montažnih rupa uzeti iz Elecrow wiki-ja kad ploča stigne.

## Razmatrano: ESP32-S3 7" (odbačeno, mala zona na 50×70)

**Elecrow CrowPanel Advance 7.0 ESP32-S3** ($36.90): ESP32-S3-WROOM-1-N16R8 (16MB flash, 8MB PSRAM), IPS 800×480 RGB panel, ~400 nita, ugrađen mikrofon, UART0/UART1/I²C konektori. Odbačeno jer je 7" zona (~15×9 cm) premala na 50×70, a 10.1" P4 je samo ~20 € skuplji.

Šta to mijenja u firmware-u:
- Arhitektura ostaje ista (ESP-IDF + LVGL), mijenja se samo BSP (`bsp_crowpanel_s3`).
- Nema HW JPEG dekodera: Spotify omot skidati u malom formatu (64–300 px).
- RGB panel + Wi-Fi/TLS u PSRAM-u traži bounce buffer, inače slika "drifta".
- Manja rezolucija (800×480) znači gušći raspored widgeta.
- Wi-Fi je na samom čipu, nema C6 koprocesora (jednostavnije).

Senzori se mogu dizati odmah na postojećim ESP32 / ESP32-S3 devkitovima dok panel ne stigne.

## Otvoreno

- [ ] Cijena pirolitičkog stakla 5 mm, 50×70 (Srbija), vidi [upit](upit-staklorezac.md)
- [ ] Koji GPIO/Crowtail port ide za UART (LD2410C) i I²C (SHT31 + BH1750). Popuniti u `hardware/sema/` kad ploča stigne.
- [ ] Veličina flash-a i PSRAM-a na ploči (bitno za OTA particije)
- [ ] Da li LD2410C radi iza drvenog rama (test prije montaže)
- [ ] Dimenzije 10.1" ploče i rupe za nosač (za stolara)
