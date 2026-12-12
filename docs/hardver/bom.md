# BOM: prvo ogledalo 50×70 (10.1" P4 + pirolitičko staklo)

> **Zastarjelo (12.12.):** izabrana je jeftina linija, Guition ESP32-8048S070. Aktuelna korpa: [korpa-prvi-komad.md](korpa-prvi-komad.md). Ovaj BOM ostaje kao premium varijanta (10.1" P4).

Stanje cijena: 11.12.2026. Kurs ~117 RSD = 1 €. ✅ = već imaš, ne kupuješ.

## 1. Ploča: CrowPanel Advance 10.1" ESP32-P4

ESP32-P4 (16 MB flash, 32 MB PSRAM), ESP32-C6 (Wi-Fi 6 / BT 5.3), 1024×600 IPS, 400 nita, mikrofoni, pojačalo za zvučnike, SD slot, 11-pin GPIO, Crowtail I²C/UART, USB-C sa USB-UART na ploči. Napajanje 5 V / 2 A. Dimenzije ploče 248×147 mm, ~960 g u paketu.

**U kutiji:** ploča, USB-A → USB-C kabl, 1× Crowtail/Grove 4-pin → Dupont kabl.

| Izvor | Cijena ploče | Dostava | Napomena |
|---|---|---|---|
| **[Elecrow direktno](https://www.elecrow.com/crowpanel-advanced-10-1inch-esp32-p4-hmi-ai-display-1024x600-ips-touch-screen-wifi-6.html)** | $60.45 (~52 €) | vidi se u korpi | zvanično, na lageru. **Preporuka** |
| [AliExpress, ESP Tech Store](https://www.aliexpress.com/item/1005012949048216.html) | 7.279 RSD (~62 €, cijena za nove kupce, inače 9.104) | 1.031 RSD | nije zvanična Elecrow radnja, porez nije uračunat, isporuka 25.12–11.1 |
| [OpenELAB (DE magacin)](https://openelab.io/products/crowpanel-advanced-10-1inch-esp32-p4-hmi-ai-display) | 86,10 € | ? | rasprodato, i iz EU ide carina za Srbiju |

### Carina i PDV u Srbiji (od 23.2.2026)

- Do **50 €**: 20% PDV + 200 RSD carinski pregled + ~60 RSD provizija.
- Preko **50 €**: 10% carina + 20% PDV na (roba + carina) ≈ **32%**, plus 200 RSD i 1% provizija.
- Izvori: [021.rs](https://www.021.rs/info/srbija/437780/posta-srbije-uvela-naplatu-carinske-deklaracije), [N1](https://n1info.rs/biznis/aliexpress-paketi-srbija-novi-troskovi/).

Ploča je sama preko 50 €, pa **računaj ~32% na ploču + dostavu bez obzira odakle ide**. Primjer: 52 € + ~12 € dostava = 64 € → **~85 € sa carinom**. Senzore naruči **posebno** (paket ispod 50 €, samo PDV).

## 2. Senzori (AliExpress, jedna narudžba ispod 50 €)

| Dio | Kom | Cijena okvirno | Zašto |
|---|---|---|---|
| HLK-LD2410**C** mmWave | **2** (1 rezerva) | ~360 RSD / kom | C verzija ima 2,54 mm pinove (Dupont), B ima 1,25 mm. Ima BLE, podešava se iz HLKRadarTool aplikacije |
| SHT31 modul (I²C, 0x44) | 2 | ~2–4 € / kom | temp/vlaga |
| BH1750 modul (I²C, 0x23) | 2 | ~1–2 € / kom | auto-svjetlina. Adrese se ne sudaraju sa SHT31 |
| HY2.0 / Crowtail 4-pin → Dupont kablovi | 3–5 | ~2 € set | jedan stiže uz ploču, treba za UART + I²C + rezerva |

Ukupno ~15–20 € + 20% PDV. TME Srbija ([katalog](https://www.tme.eu/rs/en/katalog/sensor-modules_113690/)) ima originalne module, ali skuplje. Vrijedi samo ako AliExpress kasni.

## 3. Napajanje i kablovi

| Dio | Cijena | Napomena |
|---|---|---|
| USB-C punjač **5 V / 3 A** (poznat brend) | 8–12 € | Ploča traži 2 A, a 3 A daje rezervu za Wi-Fi i zvuk. Jeftin punjač pravi treperenje ekrana |
| USB-C kabl 2 m, ugaoni (90°) na strani ploče | 4–6 € | ugaoni konektor štedi dubinu falca |
| *Opciono:* USB-C panel-mount produžetak (ženski na ram) | 3–5 € | port na dnu rama, kabl se skida kao kod pravog proizvoda |

## 4. Montaža u ram

| Dio | Cijena | Napomena |
|---|---|---|
| Ploča od MDF/šperploče 3–4 mm, mat crna, sa izrezom za ekran | stolar | zadnja maska. Crni sloj ide na ploču, **ne na premaz stakla**, pa staklo ostaje čisto |
| EVA/neopren pjena 3–5 mm samoljepljiva, traka | 3–5 € | pritiska ekran **direktno uz staklo** i štiti premaz |
| Nosači ekrana: 2 drvene letvice ili 3D print + M3 šrafovi | 2–5 € | ploča ima rupe za montažu. Mjere uzeti iz [3D fajla na Elecrow wiki-ju](https://elecrow.com/wiki/CrowPanel_Advanced_10.1inch_ESP32-P4_HMI_AI_Display_1024x600_IPS.html) |
| M3 distanceri + šrafovi set | 3–5 € | |
| Držači stakla (Z-klipse ili silikonski klinovi) + filc podloške | 2–4 € | staklo ne smije da kucka u ram |
| Kačenje: 2× D-ring + žica ili francuska letvica | 3–5 € | ogledalo je ~6–7 kg sa ramom |
| Vezice, samoljepljive bazice za kablove | 2 € | |

**Ventilacija:** ploča troši par W, ventilator ne treba. Dovoljni su prorezi gore i dolje u ramu.

**Prekidač:** ploča ima svoj power taster, a ekran se ionako gasi preko mmWave-a. Poseban prekidač ne treba.

## 5. Opciono (faza 2)

| Dio | Cijena | Za šta |
|---|---|---|
| 2× zvučnik 8 Ω 2–3 W, PH2.0-2P | 3–5 € | zvuk notifikacija, glasovni asistent (mikrofoni su već na ploči) |
| microSD 8–32 GB | ✅ vjerovatno imaš | fontovi i slike, ako ih flash ne primi |
| APDS-9960 | ~2 € | gestovi, treba otvor u ramu jer ne vidi kroz staklo |

## 6. Šta već imaš i kako se koristi

| Imaš | Upotreba |
|---|---|
| ✅ ESP32 devkit | bring-up LD2410C (UART 256000) dok ploča putuje: logika prisustva i podešavanje gate-ova |
| ✅ ESP32-S3 devkit | bring-up SHT31 + BH1750 (I²C) i test Wi-Fi/MQTT/ntfy koda. Kasnije može biti zaseban senzorski čvor ili druga soba |
| ✅ breadboard, Dupont žice, lemilica, multimetar, USB kablovi | sve za bring-up i šemu |
| ✅ USB-UART | **ne treba**: ploča ima USB-UART na sebi |

## 7. Staklo i ram

- Staklo: pirolitičko polupropusno 5 mm, 50×70, vidi [upit-staklorezac.md](upit-staklorezac.md).
- Ram: stolar. Upute su u [README.md](README.md#za-stolara).

## Ukupno

| Stavka | € |
|---|---|
| Ploča sa dostavom i carinom (Elecrow) | ~85 |
| Senzori + kablovi sa PDV-om | ~20 |
| Napajanje + kabl | ~15 |
| Montaža (pjena, šrafovi, klipse, kačenje) | ~15 |
| **Elektronika i sitnice** | **~135** |
| Staklo | ponuda |
| Ram | stolar |

Realno, sa staklom i ramom ide preko 150 €. Gdje se može uštedjeti: AliExpress akcija za ploču (ako padne ispod ~55 € sa dostavom), jedan senzor umjesto dva, bez panel-mount USB-C-a.
