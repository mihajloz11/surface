# Jeftina linija: ESP32-S3 + 7" panel (za prodaju)

Cilj: najniža cijena po komadu u seriji, uz custom veličinu ogledala. Elektronika je ista za svako ogledalo, a po mjeri se rade samo staklo i ram.

Cijene sa AliExpress-a, 11.12.2026, ~117 RSD = 1 €. "Nova cijena" je popust za nove kupce i važi jednom.

## Opcije, rangirano

| # | Opcija | Cijena elektronike | Svjetlina | Rad | Mana |
|---|---|---|---|---|---|
| 🥇 | **[Guition ESP32-8048S070](https://www.aliexpress.com/item/1005008500705188.html)**: ESP32-S3 N16R8 + 7" IPS 800×480 na jednoj ploči, verzija **bez touch-a** | 2.925 RSD (~25 €) nova cijena, inače do 7.314 RSD. Realno 25–40 € | nije navedeno, kupci kažu "bright". Provjeriti kroz staklo | nula lemljenja, senzori na konektore | 7" zona je mala na 50×70 |
| 2 | Goli 7" RGB panel (40/50-pin, [primjer](https://www.aliexpress.com/w/wholesale-7-inch-800x480-rgb-40pin-tft-lcd.html)) + FPC adapter + boost za pozadinsko svjetlo + tvoj S3 devkit | panel ~1.100–1.600 RSD (~10–13 €) + ~3 € | 300–400 nita kod boljih panela | 20+ žica (16 bit podataka + sync + PCLK ~16 MHz), boost za LED | Dupont žice na 16 MHz daju smetnje i nestabilnu sliku. Uštedi ~10 € naspram #1, a gubi se pouzdanost. Ima smisla tek sa svojim PCB-om (vidi dolje) |
| 3 | SPI 4" ST7796 / ILI9488 480×320 + bilo koji ESP32 | ~830–1.270 RSD (~7–11 €) | ~250–300 nita | 8 žica | ekran 8,6×5,6 cm, premalo za 50×70. Samo za mini ogledala (kupatilo, hodnik) |
| 4 | Polovni monitor + HDMI + Pi/thin client | monitor 3–6 hilj. RSD polovno + Pi 5 2GB $77.50 ili thin client | 250 nita | malo | skuplje od #1, teško i debelo, polovni dijelovi se ne ponavljaju u seriji |
| — | Elecrow 10.1" P4 (dosadašnji izbor) | ~52 € + carina (>50 €) ≈ 85 € | 400 nita | nula | 3× skuplje. Ostaje za **premium** veće ogledalo |

## Zaključak

**Za prodaju je pobjednik ESP32-8048S070.** To je upravo "S3 + goli 7" panel", samo već povezano na jednoj ploči, i ne može se sastaviti jeftinije od kupljenog dok se ne pravi svoj PCB. Pošto je ispod 50 €, plaća se samo 20% PDV i 200 RSD, bez carine.

Iskreno: DIY od golog panela i devkita **nije jeftiniji** na 1–10 komada. Postaje jeftiniji tek sa sopstvenom pločom.

## Kad se ide na sopstveni PCB (20+ komada)

ESP32-S3-WROOM-1-N16R8 modul (~4–5 € na veliko) + goli 7" panel (~10 €) + boost za LED + LD2410C konektor na jednoj ploči (JLCPCB sa montažom). Realno **~20 €/kom** za elektroniku, ali tek kad se razvoj PCB-a isplati. Tvoj BSP iskustvo tu pomaže, ali to je faza 3.

## Cijena po komadu (jeftina linija, 50×70)

| Stavka | € |
|---|---|
| ESP32-8048S070 bez touch-a + PDV | 30–48 |
| LD2410C + SHT31 (BH1750 opciono) | 5–7 |
| Punjač 5 V/2 A + kabl | 6–8 |
| Pjena, maska, šrafovi, kačenje | 5–8 |
| **Elektronika i sitnice** | **~45–70** |
| Staklo (pirolitičko 50×70) | ponuda |
| Ram (drvo, po mjeri) | stolar |

Ako se kupuje 5–10 ploča odjednom, paket prelazi 50 €, pa ide carina (~32%). Naručivati po 1 ploču u paketu ili računati carinu u cijenu.

## Custom veličine

- Elektronika ista za sve veličine, pa se zona ekrana uvijek postavlja na istu visinu (npr. gornja trećina).
- Po mjeri se mijenjaju samo staklo i ram, što staklorezac i stolar svakako rade po mjeri.
- Veća ogledala (80×120 i više) dobijaju premium varijantu sa 10.1" P4.

## Tvoj ESP32 / ESP32-S3

Isti čip kao na 8048S070, pa se sav kod (senzori, Wi-Fi, ntfy, Spotify) piše i testira na tvom S3 devkitu prije nego stigne ploča. Za samo tjeranje 7" panela tvoj devkit nije praktičan, zbog razloga iz opcije #2.
