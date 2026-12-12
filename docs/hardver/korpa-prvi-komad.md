# Korpa za prvi komad (Guition ESP32-8048S070 + senzori)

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
- Slobodnih pinova praktično nema. LD2410C ide na UART (P1), SHT31 i BH1750 dijele I²C. Ovo je dovoljno, ništa ne fali.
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
- pirolitičko two-way 4–6 mm: ~3.500–6.000 RSD (30–50 €), zavisi da li ga imaju na lageru;
- obično float staklo 4 mm + mirror folija (~1.100 RSD sa Ali-ja): ~2.000–2.500 RSD (17–21 €), lošiji odsjaj.

**Prvi komad komplet (bez stolara): ~100–125 € sa pirolitičkim, ~90–100 € sa folijom.**

## Šta ne kupovati

- Touch verziju ploče (skuplja, touch kroz staklo ne radi).
- PIR senzor (ne vidi kroz staklo).
- BME280 (Kelco 1.094 RSD) umjesto SHT31: skuplji, a pritisak ne treba.
