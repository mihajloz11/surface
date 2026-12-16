# Korpa za prvi komad

> Korpa od 12.12. čuva poređenje dobavljača i tadašnje cijene. Za prvi prototip važi [aktuelni plan kupovine](../plan/Surface-plan-kupovine.md).

> **ODLUKA 12.12. popodne:** sva elektronika iz **Maline314** (Beograd). AliExpress ne treba. Guition ESP32-8048S070 sa AliExpress-a je samo rezerva, ako Malina proda zadnju ploču.

## Finalna korpa: Malina314 (cijene sa PDV, 12.12.)

| Stavka | Cijena |
|---|---|
| [Waveshare ESP32-S3-LCD-7, bez touch-a](https://malina314.com/proizvod/esp32-s3-7inch-display-nt/) (IPS 800×480, 345 nita, **1 na stanju**) | 3.990 |
| [Waveshare HMMD mmWave 24 GHz](https://malina314.com/proizvod/human-micro-motion-detection/) × 2 | 718 |
| [BME280](https://malina314.com/proizvod/bme280-senzor-tem-vl-vaz-prit/) (I²C; DHT22 1.190 traži slobodan GPIO kojeg nema) | 1.790 |
| [Adapter USB-C 5 V / 3 A](https://malina314.com/proizvod/strujni-adapter-napajanje-usb-tip-c-5v-3a/) | 790 |
| [Jumper Ž/Ž 40 kom](https://malina314.com/proizvod/set-jumper-kablova-f-f-10-boja-40-kablova-po-20cm/) | 199 |
| **Ukupno** | **7.487 RSD (~64 €)** |
| [USB-C produžni ugaoni](https://malina314.com/proizvod/usb-c-extension-cable-b/) (opciono) | 490 |

Preuzimanje: magacin Ratka Mitrovića 75V, Beograd (plaćeno na sajtu), ili kurir. Senzor svjetla izbačen (Malina nema BH1750, a Waveshare ne može PWM prigušivanje): noćni režim po satu i zalasku sunca. Kondenzator 1000 µF samo ako bude resetova (Kelco).

Gvožđara: pjena, 3M traka, crna traka, crna boja/filc, odbojnice, kuke ≈ 1.900 RSD. **Elektronika + sitnice ≈ 9.400 RSD (~80 €); sa staklom ~110–132 €.**

## Ista/slična ploča drugdje (do vrata)

| Ploča | Gdje | Do vrata | Čekanje | PWM |
|---|---|---|---|---|
| Waveshare ESP32-S3-LCD-7 | Malina314 | **3.990** | odmah | ne |
| Guition 8048S070 | AliExpress (akcija) | ~3.800–4.820 sa PDV | 2–4 sed. | da |
| Zamjenski 7" S3 ([oglas](https://www.aliexpress.com/item/1005012795233320.html)) | AliExpress | 5.708 + PDV ako nije uračunat | 2–4 sed. | ? |
| Elecrow CrowPanel 7" S3 touch, nekorišćen | KupujemProdajem, Novi Sad | 4.860 + pošta | dani | ? |
| Waveshare ESP32-S3-Touch-LCD-7 | Elektroleum | 5.000 | po porudžbini | ne |
| Guition 8048S070C | TinyTronics NL | 37 € + EU dostava + PDV | — | ukinut |
| Temu | — | nije provjereno (sajt traži ručnu verifikaciju) | — | — |

Nijedan domaći prodavac nema Guition 8048S070. Pobjednik: Malina.

---

# Stara verzija: Guition ESP32-8048S070 (rezerva)

> **Dopuna 12.12. (lekcije iz tuđih buildova):** konačan plan sa redoslijedom, tabelom grešaka i dopunjenom korpom je u [Surface-plan-kupovine.pdf](Surface-plan-kupovine.pdf). Dodato: 2. LD2410C (test kroz staklo, rezerva), ploča i senzori kao **dvije odvojene narudžbe** (ploča sama sigurno ispod 50 €), crna mat boja/filc za unutrašnjost rama, silikonske odbojnice za staklo, kondenzator 1000 µF/10 V na 5 V ulaz. Novi zbir: elektronika ~80–87 €, sa pirolitičkim staklom ~110–140 €.

> **Finalno (12.12. podne):** jedini važeći izvor je [Surface-plan-kupovine.pdf](Surface-plan-kupovine.pdf) i ovaj fajl.

## Referentni izgled

[Smart mirror with openHASP, 7" ESP32](https://community.home-assistant.io/t/smart-mirror-with-ha-openhasp-a-7-display-powered-by-esp32/696095) (Home Assistant community): **ista ploča ESP32-8048S070 bez touch-a**, Mirropane chrome 4 mm (8%), drveni ram, ekran zalijepljen uz staklo, jedan USB-C kabl. Ekran ugašen dok se ne aktivira. Mi: LD2410C umjesto prekidača, staklo ~20%.

## Korekcija: staklo

- Propuštanje je najvažniji broj. Tražiti **~20% (Pilkington MirroView)**. Klasično špijunsko Mirropane je 8–11%: radi (referentni build), ali tamnije. 50/50 (~45%) ne, vidi se unutrašnjost.
- **Premaz okrenut ka sobi**, ekran na staklenu stranu (Pilkington ATS 191).
- Poleđina stakla van zone ekrana mat crno.

## Domaće radnje (provjereno 12.12.)

| Stavka | Srbija / BiH | AliExpress |
|---|---|---|
| 8048S070 | nema (Kelco, Elektroleum, OLX.ba) | ~3.800 RSD |
| LD2410 | Elektroleum LD2410B 1.300 RSD | LD2410C ~360 RSD |
| SHT31, BH1750 | nema; Kelco AHT21 600 RSD (nema na stanju) | ~200–300 RSD |
| Raspberry Pi Zero 2 W | Elektroleum 4.000 RSD, po porudžbini | n/a |
| Pi 4/5 | OLX.ba 309 / 405 KM (4GB) | n/a |

Raspberry Pi ne treba: Pi Zero 2 W + 7" HDMI ekran je duplo skuplje od Guition ploče.

## BiH umjesto Srbije

UIO BiH: pošiljka do **300 KM (~153 €)** bez carine i PDV-a; iznad 10% carina + 17% PDV. Naša korpa u BiH ~5.500 RSD (~47 €) umjesto ~7.140 RSD: **ušteda ~14 €**, sve u jednoj narudžbi. Dostava 15–30 dana.

## Lekcije iz tuđih buildova (kratko)

| Greška | Mjera |
|---|---|
| Siv pravougaonik ekrana kroz ogledalo | crna pozadina UI, BH1750 noću spušta backlight, LD2410C gasi kad nikog nema |
| Vidi se unutrašnjost rama | unutrašnjost i zadnja ploča mat crno, crna traka oko ekrana |
| Ekran nije priljubljen (dupla slika) | EVA pjena pritiska ekran uz staklo |
| Bijele mrlje na IPS od pritiska | meka pjena, ravnomjeran pritisak |
| Radar ne vidi kroz premaz ogledala | LD2410C iza drveta rama, test prije zatvaranja |
| Lažno prisustvo LD2410 | max gate 3–4, pragovi po gate-u kad je ram zatvoren |
| UART0 (43/44) zauzet CH340 logom | LD2410C na UART1 preko GPIO17/18 (P4/P5) ili samo OUT pin; UART0 ostaje za log |
| S3 RGB slika pliva uz Wi-Fi | bounce buffer, PCLK 12–16 MHz, cache line 64B, XIP iz PSRAM |
| Pogrešan pinout 4,3" vs 7", revizije v1.1/v1.3 | pinout baš za 8048S070, provjeriti reviziju |
| Brownout resetovi | dobar 5 V/2 A adapter, kabl ≤2 m, 1000 µF |
| Težina stakla (4 mm ≈ 3,5 kg) | brušene ivice, utor ≥35 mm, odbojnice, 2 kuke |
| Ram se ne može otvoriti | zadnja ploča na šarafe, USB-C dostupan |

Stanje: 12.12.2026. Kurs ~117 RSD = 1 €. Zamjenjuje BOM za 10.1" P4 (`bom.md`), koji ostaje kao premium varijanta.
"(procjena)" = cijena nije provjerena na konkretnom oglasu danas, raspon iz pretrage.

## Pravila carine (RS, od 23.2.2026)

- Paket ≤ 50 €: 20% PDV + 200 RSD taksa + ~60 RSD provizija.
- Paket > 50 €: 10% carina + 20% PDV (≈32%) + 200 RSD + 1% provizije.
- **Svaki AliExpress paket drži ispod 50 €.** Ploča po punoj cijeni (7.314 RSD) prelazi limit; kupuj je samo po akcijskoj / new-user cijeni (~2.900–4.000 RSD).

## Ploča: šta ima, šta ne

- 5 V preko USB-C; P1 konektor: 5V, GND, TX (GPIO43), RX (GPIO44).
- I²C (SDA GPIO19, SCL GPIO20) izveden na konektor. Dijele ga touch kontroler (na no-touch verziji slobodno) i USB D-/D+ (USB i I²C istovremeno ne idu).
- Backlight na GPIO2 (PWM preko boost drajvera) za noćno zatamnjenje.
- Slobodnih pinova praktično nema. LD2410C ide na UART1 preko GPIO17/18 (P4/P5, dijele se sa speaker pojačalom koje ne koristimo) ili samo OUT pin; UART0 (P1, 43/44) ostaje za CH340 log/flash. SHT31 i BH1750 dijele I²C (19/20).
- Konektori su mali JST (na Sunton/Guition pločama najčešće 1,25 mm 4-pin; pitch provjeri na fotki oglasa prije narudžbe).

## Tabela: Srbija vs AliExpress

| # | Stavka | Srbija | AliExpress | Gdje |
|---|---|---|---|---|
| 1 | Guition ESP32-8048S070, **Without Touch** | nema | [2.925–4.000 RSD](https://www.aliexpress.com/item/1005008500705188.html) | **Ali** |
| 2 | HLK-LD2410C (mmWave prisustvo) | nije nađen u RS radnjama | ~360 RSD | **Ali** |
| 3 | SHT31 modul (temp/vlaga) | Kelco nema; AHT21 600 RSD (nema na stanju) | ~250–400 RSD (procjena) | **Ali** |
| 4 | BH1750 (svjetlo, za auto-osvjetljenje) | nije nađen | ~150–250 RSD (procjena) | **Ali** |
| 5 | JST 1,25 mm 4-pin kablovi, set 10 kom | rijetko | ~150–250 RSD (procjena) | **Ali** |
| 6 | USB-C kabl 2 m, ugaoni 90° (kabl ide uz ram) | ~600–900 RSD | ~250–400 RSD (procjena) | **Ali** |
| 7 | 5 V / 2 A USB adapter | ~600–900 RSD (Kelco, tehnika) | slično + čekanje | **RS** (ili punjač koji već imaš = 0) |
| 8 | Dupont Ž-Ž kablovi (bring-up) | ~200 RSD | ~150 RSD | RS (odmah) / već imaš |
| 9 | Montaža: EVA pjena 3–5 mm, 3M dvostrana traka, crna mat traka za maskiranje oko ekrana | ~600–900 RSD (gvožđara/papirnica) | jeftinije ali sitno | **RS** |
| 10 | Ram sitnice: D-prstenovi/kuka za kačenje, šarafi, filc podloške, 2 ventilaciona otvora (bušenje) | ~400–600 RSD | n/a | **RS** (stolar/gvožđara) |

## Preporučena korpa

**AliExpress, jedan paket do 50 €** (stavke 1–6):

| | RSD |
|---|---|
| Ploča (akcijska cijena, realno) | ~3.800 |
| LD2410C | ~360 |
| SHT31 | ~300 |
| BH1750 | ~200 |
| JST 1,25 kablovi | ~200 |
| USB-C 2 m ugaoni | ~300 |
| **Zbir** | **~5.160 (~44 €)** |
| + PDV 20% + 200 + 60 RSD | ~1.290 |
| **Ukupno Ali** | **~6.450 RSD (~55 €)** |

Ako prodavci šalju odvojeno (ploča i senzori iz različitih radnji), svaki paket ide posebno; i dalje svaki ispod 50 €, samo +260 RSD takse po paketu.

**Srbija** (stavke 7–10): ~1.800–2.600 RSD (~15–22 €). Adapter 0 ako koristiš postojeći punjač.

**Elektronika + sitnice ukupno: ~8.300–9.000 RSD ≈ 70–77 €.**

## Staklo (okvirno, nije dio ovog istraživanja)

Konačnu cijenu daje staklorezac (upit: `upit-staklorezac.md`). Okvirno za 50×70:
- pirolitičko two-way 4 mm, ~20% (MirroView): ~3.500–6.000 RSD (30–50 €), zavisi da li ga imaju na lageru;
- obično float staklo 4 mm + mirror folija (~1.100 RSD sa Ali-ja): ~2.000–2.500 RSD (17–21 €), lošiji odsjaj.

**Prvi komad komplet (bez stolara): ~100–125 € sa pirolitičkim, ~90–100 € sa folijom.**

## Šta ne kupovati

- Touch verziju ploče (skuplja, touch kroz staklo ne radi).
- PIR senzor (ne vidi kroz staklo).
- BME280 (Kelco 1.094 RSD) umjesto SHT31: skuplji, a pritisak ne treba.
