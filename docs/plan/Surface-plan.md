# Surface: plan za prvi komad

**Stanje 23.12.2026.** Ovaj plan važi umjesto starijih planova za 7" ESP32 ploču.

## Šta pravimo

Ogledalo 50 × 70 cm sa ekranom iza stakla, u drvenom ramu koji praviš sam. Pokazuje sat, vrijeme, prognozu, kalendar i temperaturu u sobi. Pali se kad priđeš.

| Dio | Izbor | Status |
|---|---|---|
| Staklo | sivi Stopsol 4 mm, 500 × 700, dva komada ([detalji](#staklo)) | **Odlučeno.** Jedan se kupuje, jedan možda stiže besplatno |
| Računar | Raspberry Pi 3 Model B, 1 GB, sa karticom 16 GB i kućištem ([KP](https://www.kupujemprodajem.com/kompjuteri-desktop/mini-pc/raspberry-pi-3-model-b-1gb-ram-16gb-microsd/oglas/197870439)) | **Odlučeno.** Oglas aktivan 23.12, dogovoriti preuzimanje (Palilula) |
| Ekran | polovan monitor bez postolja, prijedlog Dell P2217H 21,5" ([KP](https://www.kupujemprodajem.com/kompjuteri-desktop/monitori/dell-ips-led-full-hd-hdmi-monitor-22/oglas/197969093)) | **Otvoreno** |
| Ram | lice od letve 20 × 50, kutija od letve 40 × 60 | Zavisi od monitora |
| Senzori | radar HMMD i DHT11 | Već imaš |

## Staklo

Dva komada istog tipa: jedan kupuješ, a drugi je besplatan ako ga Tinis ima.

| | Euro-Profil | Tinis Co |
|---|---|---|
| Staklo | sivi Stopsol 4 mm, šifra `S01B0005546` | sivi Stopsol 4 mm, po istom upitu |
| Mjera | 500 × 700 mm | traženo 500 × 700, može i druga mjera |
| Ivice | KP obrada u krug | nije dogovoreno |
| Cijena | 2.500 RSD | besplatno, samo ako imaju ostatak |
| Preuzimanje | magacin na Makišu | nije dogovoreno |
| Status | prihvaćeno 23.12, čeka se odgovor | komad i mjera nisu potvrđeni |

**Da li su ista?** Vjerovatno, ali nije potvrđeno. Nijedan prodavac nije naveo proizvođača ni premaz. Pitaj obojicu: „Koji je tačan naziv i proizvođač, i koja je strana premaz?"

Ako je u pitanju AGC Stopsol Classic Grey, podaci su:

| Debljina | Propušta svjetla | Odraz, strana sa premazom | Odraz, druga strana | Izvor |
|---|---:|---:|---:|---|
| **4 mm (naše)** | 24% | 34% | 13% | [AGC deklaracija](https://www.iglass.gr/wp-content/uploads/2022/10/CE-AGC-StopSol-Classic-Grey-1.pdf) |
| 6 mm, za poređenje | 19% | 34% | 10% | [AGC tehnički list](https://www.agc-yourglass.com/sites/default/files/2025-05/TDS_Stopsol_1224_EN.pdf) |

- **Premaz ide ka sobi.** Okrenuto naopako, ogledalo ima skoro tri puta slabiji odraz.
- **Kako naći premaz:** pogledaj odraz sa obje strane. Strana sa jačim odrazom je premaz. Označi je trakom.
- **Težina:** oko 3,5 kg po komadu.
- **Koji ide u ram:** probaj oba ispred ekrana i uzmi bolji. Drugi ostaje kao rezerva ili za probe.

## Troškovi

| Stavka | RSD |
|---|---:|
| Staklo, jedan komad (drugi je besplatan ili ga nema) | 2.500 |
| Pi 3B 2.000 + adapter 800 | 2.800 |
| Dell P2217H, 35 € | 4.100 |
| Letve i šperploča | 4.000 [P] |
| Crna folija, filc, vijci, ljepilo, HDMI kabl | 2.500 [P] |
| Dostava monitora | 500 [P] |
| **Ukupno** | **16.400 (oko 140 €)** |

[P] je procjena, cijene nisu provjerene. Granica je 150 €, pa ostaje oko 10 €. 3D štampa nije uračunata.

## Dva rizika

1. **Slika može biti blijeda danju.** Dell ima [250 nita](https://manualmachine.com/dell/p2217h/7144847-brochure). Ako staklo propušta 24% (podatak za AGC Stopsol Classic Grey, za naše nije potvrđen), kroz njega prolazi oko 60 nita. Cilj je bio 80 do 120. Uveče bi trebalo da bude dobro, a pored prozora vjerovatno slabo.
2. **Odraz je slabiji od pravog ogledala.** Isti tip stakla odbija oko 34% svjetla, a MirroView 65%.

Zato se staklo i monitor probaju zajedno **prije nego što se reže drvo**.

## Redoslijed

### 1. Kupovina
- [ ] Euro-Profil: potvrda cijene, roka i preuzimanja. Pitaj za tačan naziv stakla i stranu premaza.
- [ ] Tinis: da li imaju komad, koje mjere i kad može da se preuzme.
- [ ] Pi 3B: uzmi i originalni adapter. Na licu mjesta provjeri da se pali i daje sliku na HDMI.
- [ ] Monitor: potvrdi izbor. Prije plaćanja traži sliku upaljenog ekrana na crnoj i bijeloj pozadini.
- [ ] Letve **ne kupuj** dok monitor nije kod tebe i izmjeren.

### 2. Proba na stolu
- [ ] Pi na monitor preko HDMI, crna pozadina i veliki bijeli sat.
- [ ] Staklo ispred ekrana, sve oko ekrana pokriveno crnim. Gledaj sa 1 do 2 m, danju i uveče.
- [ ] **Prolazi** ako se sat čita danju na mjestu gdje će visjeti, a odraz lica ti je dovoljno dobar.
- [ ] **Ako ne prolazi:** prvo pojačaj svjetlinu i kontrast, pa probaj tamnije mjesto. Ako ni to ne pomogne, treba svjetliji ekran.

### 3. Ram
- [ ] Izmjeri monitor bez postolja: širina, visina, debljina, gdje izlaze kablovi.
- [ ] Prepraviti 3D model na te mjere, pa tek onda kupiti letve i štampati držače.
- [ ] Monitor stoji uspravno i šarafi se na VESA 100 × 100 u poleđinu od šperploče, ne na staklo. Pi ide pored njega.
- [ ] Sa Dellom iza stakla ostaje oko 55 mm, a monitor je debeo 50 mm. Kablovi zato moraju ići sa strane.
- [ ] Prednji sloj: crna folija na staklu svuda osim ispred ekrana.
- [ ] Radar iza tankog drveta gore, DHT11 dole, dalje od toplote monitora.
- [ ] Cijelo ogledalo je oko 11 do 12 kg [P], pa kačenje i tiple biraj prema zidu.

> **Struja:** Dell prima 220 V direktno. Ne otvaraj ga, ugrađuje se u svom kućištu. Kabl mora biti rasterećen na izlazu iz rama. Troši oko 17 W, pa ram treba veće otvore za vazduh dole i gore nego u sadašnjem modelu.

### 4. Softver
Može da krene čim stigne Pi, ne čeka ram.

- [ ] Raspberry Pi OS Lite, bez desktopa.
- [ ] Prikaz u **LVGL-u preko DRM/KMS** ([dokumentacija](https://docs.lvgl.io/master/details/integration/embedded_linux/drivers/drm.html)). Prijedlog umjesto Chromiuma, jer Pi 3 ima samo 1 GB RAM-a. Prvo provjeriti rotaciju slike za 90°.
- [ ] Verzija 1: sat, datum, prognoza (MET Norway), kalendar (ICS, i događaji koji se ponavljaju).
- [ ] Verzija 2: DHT11 na GPIO4, radar TX na GPIO15 (UART). Pali ekran kad si bliže od 1,2 m, gasi ga kad odeš.
- [ ] Kasnije: notifikacije i Spotify.

### 5. Kačenje i provjera
- [ ] Sklopljeno ogledalo radi nekoliko sati na stolu, provjeriti da se ne grije.
- [ ] Okačiti, pa 7 dana rada bez diranja. Tada je prvi komad gotov.

## Šta odlučuješ ti
1. **Monitor:** Dell P2217H ili neki drugi.
2. **Mjesto na zidu:** što dalje od direktnog svjetla, sa utičnicom blizu.

Biznis dio čeka dok prvi komad ne odradi tih 7 dana.
