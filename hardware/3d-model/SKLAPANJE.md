# Sklapanje ogledala Surface 50 × 70

Sve se radi sa **licem na stolu** (ćebe ili karton ispod), slike su odozgo, sa zadnje strane.

## Šta treba

**Alat**

| Alat | Za šta |
|---|---|
| Gerung testera ili kutija za kose rezove + leđna testera | 8 rezova pod 45° |
| Trakasta stega za ramove (ili 4 ugaone stege) + 2 stolarske stege | lijepljenje uglova |
| Akumulatorska bušilica-odvijač | rupe i vijci |
| Burgije za drvo Ø2,5 / 3,5 / 4,5 / 6 / 8 + upuštač | |
| **Forstner burgija Ø35** (ona za šarke) | rupa za radar |
| Ubodna testera | otvor na poleđini, francuska letvica pod 45° |
| Lemilica | M3 inserti u nosač ekrana |
| Brusni papir 120 / 180 / 240 + brusni blok, metar, ugaonik, olovka | |

**Drvo i ploče**

| Kom | Materijal | Reži na |
|---:|---|---|
| 2 | letva **20 × 50**, 2 m (smrča/bor rendisana, ili hrast) | iz svake: 786 + 586 mm (duža mjera = spoljna ivica, oba kraja 45°) |
| 2 | letva **40 × 40**, 2 m | iz svake: 782 + 582 mm (oba kraja 45°) |
| 1 | HDF ili šperploča 4 mm | **576 × 776** (isječi u prodavnici), otvor 194 × 116 sam ubodnom |
| 1 | šperploča 18 mm, 420 × 120 | po dužini na pola pod 45° (francuska letvica) |

Kupi po jednu letvu više za probne rezove. Ako u radnji nema tačno 20 × 50 i 40 × 40, uzmi najbližu i upiši mjeru u `src/spec.py`.

**Vijci i sitnice**

| Kom | Stavka | Gdje |
|---:|---|---|
| 18 | vijak za drvo 4 × 50, upuštena glava | kutija → lice |
| 16 | vijak 3,5 × 16 | ugaonici → kutija |
| 8 | vijak 3,5 × 30 | držači stakla → kutija |
| 2 | vijak 3,5 × 25 | nosač DHT11 |
| 15 | vijak 3 × 20 | poleđina → kutija |
| 4 + 2 | vijak 4 × 50 / 4 × 35 | letvica / odstojnici → kroz poleđinu u kutiju |
| 3 | vijak 5 × 60 + tipla 8 (gips: anker) | letvica na zid |
| 4 | M3 heat-set insert (rupa Ø4,0) + 4 × M3 × 10 | nosač ekrana, stezaljke |
| 4 | M3 × 12 + matica + podloška | servisni poklopac |
| 1 | ljepilo za drvo D3 (PVA) | uglovi, lice + kutija |
| 2,5 m | samoljepljivi crni filc 6 × 1 mm | lice, gdje naliježe staklo |
| 8 | filc/EPDM 30 × 14 × 1,5 | stopa svakog držača stakla |
| 0,7 m | 3M VHB 12 mm (5952 ili 4910) | nosač ekrana → staklo |
| ~0,4 m² | **mat crna samoljepljiva folija** (ili crni flok papir, ili mat crni sprej) | zadnja strana stakla, svuda osim ispod nosača ekrana |
| 2 × 12 cm | EVA pjena 3 mm | ispod stezaljki |
| 3–4 | kablovske vezice 2,5 mm | kablovi za stezaljku, USB za uvodnicu |
| | žice: radar ~15 cm, DHT11 ~55 cm (dupont Ž/Ž) | |

---

## 0. Prije svega: probe (1 veče)

1. **Ekran:** izmjeri ploču šublerom (debljina LCD-a, ukupna debljina, gdje je slika i gdje su USB-C). Ako se razlikuje od `src/spec.py`, upiši i ponovo izvezi nosač ekrana.
2. **Radar kroz drvo:** na otpatku letve 20 × 50 izbuši Ø35 dubine 15 (ostaje 5 mm drveta). Radar 6 mm iza drveta, 10 prilazaka i mirno stajanje. Ako ne vidi, tanji zid (4 mm) ili drugo drvo.
3. **Staklo:** zalijepi papir 15 × 9 cm iza ogledala i pogledaj sa 1,5 m da li ti je veličina ekrana dovoljna.

## 1. Lice (4 letve 20 × 50)

![Lice](renders/koraci/k01_lice.png)

- Reži gering 45° na oba kraja: **2 × 786 mm i 2 × 586 mm** (spoljna ivica). Prvo probni rez na otpatku i provjeri ugaonikom da dva komada daju 90°.
- **Gornja letva:** sa zadnje strane izbuši **Ø35 dubine 15 mm** na sredini, 28 mm od unutrašnje ivice (crtež 01). Graničnik na burgiji ili traka na 15 mm.
- Zaobli spoljnu prednju ivicu brusnim papirom (R2) i obori ivicu oko ogledala 1 mm. Brusi sad, dok su komadi ravni.
- Ljepilo na geringe, trakasta stega, provjeri dijagonale (moraju biti iste). Suši 1 h.

## 2. Kutija (4 letve 40 × 40 + 4 ugaonika)

![Kutija](renders/koraci/k02_kutija.png)

- Gering 45°: **2 × 782 mm i 2 × 582 mm**.
- Busi prije lijepljenja (crteži 03, 04, 05):
  - **gornja:** Ø35 kroz, na sredini; kanal 8 × 6 od rupe ka unutra na zadnjoj ivici; 4 × Ø8 odozgo (x = ±60, ±100), 15 mm od prednje ivice kutije (strana koja ide na lice);
  - **donja:** 3 × Ø8 odozdo (x = +40, +80, +120), 15 mm od prednje ivice, i 3 × Ø6 za DHT11 (x = −81, −90, −99), na sredini (20 mm);
  - **sve četiri:** rupe Ø4,5 kroz za vijke u lice, upuštene Ø9 sa zadnje strane.
- Iznutra mat crno.
- Ljepilo na geringe, stega, pa **ugaonik u svaki ugao** sa 4 vijka 3,5 × 16, 4 mm od zadnje ivice. Ugaonik drži 90°.

## 3. Ram: kutija na lice

![Ram](renders/koraci/k03_ram.png)

- Ljepilo po zadnjoj strani lica gdje ide kutija. Kutija na lice, **2 mm uvučena od spoljne ivice svuda** (podmetni 2 mm lajsnu kao graničnik).
- Kroz rupe u kutiji izbuši pilot Ø2,5 dubine 9 u lice, pa 18 vijaka **4 × 50**. Vrh vijka ostaje 10 mm od prednje strane, sprijeda se ništa ne vidi.
- Ljepilo koje iscuri obriši vlažnom krpom odmah. Suši preko noći, pa ulje ili lak (**bez metalik pigmenta** ispred radara).

## 4. Staklo: crna folija i nosač ekrana (na stolu, prije rama)

![Staklo i nosač](renders/koraci/k04_staklo_priprema.png)

Zašto crno: polupropusno ogledalo propušta svjetlo, pa se bez crne pozadine iza stakla vidi unutrašnjost rama i ogledalo izgleda sivo. Crno mora biti **svuda osim ispod nosača ekrana**, a nosač je sam crn i ima crni rub oko slike, pa svjetlo ne curi.

1. Očisti zadnju stranu stakla izopropil alkoholom (strana bez ogledalnog premaza; MirroView i Stopsol premaz gleda ka sobi).
2. Označi mjesto nosača: gornja ivica prirubnice **75 mm od gornje ivice stakla**, bočno **156 mm** od lijeve i desne ivice (pravougaonik 188 × 121 mm).
3. Crna folija na cijelu zadnju stranu, **osim tog pravougaonika** (izreži ga skalpelom po liniji). Ili zalijepi papir na pravougaonik i ofarbaj mat crnim sprejom.
4. VHB traka na prirubnicu nosača, prisloni u pravougaonik, pritisni 30 s. Puna čvrstoća za 24–72 h, sobna temperatura.
5. Utisni 4 M3 insert u stubove nosača lemilicom (~220 °C).

## 5. Staklo u ram

![Staklo u ramu](renders/koraci/k05_staklo_u_ram.png)

- Crni filc 6 × 1 mm na zadnju stranu lica, gdje naliježe staklo.
- 2 podmetača na donju unutrašnju stranu kutije, staklo licem dole u ram (nosač ekrana gore).
- 8 držača stakla sa filcom ispod stope: prisloni uz unutrašnju stranu kutije, spusti na staklo dok filc lagano ne pritisne, zategni 3,5 × 30 kroz prorez. Staklo ne smije da se pomjera, ali ne preteži.

## 6. Ekran (ploča = mikrokontroler + ekran)

![Ekran](renders/koraci/k06_ekran.png)

- Waveshare ploča je **mikrokontroler i ekran u jednom**, pa je nosač ekrana ujedno i držač MCU-a: nema posebne kutije za elektroniku.
- LCD licem u nosač, crni rub prelazi preko ivice ekrana.
- EVA pjena na 2 stezaljke, stezaljke preko ploče, 4 × M3 × 10 lagano. Ploča treba da stoji čvrsto, ne da se savija.
- Kroz proreze na stezaljkama vezicama veži kablove senzora i USB-C, da ne vuku konektore.

## 7. Senzori i kablovi

![Senzori](renders/koraci/k07_senzori.png)

- **Radar:** ploča u nosač **antenom ka drvetu**, igle ka vrhu rama; uskoči ispod dva ispupčenja. Ispred antene ostaje 6,2 mm vazduha (Waveshare uputstvo za kućište), pa 5 mm drveta. Nosač u rupu Ø35 do dna, žice kroz prorez i kanal u šupljinu.
- **DHT11:** modul u kutijicu senzorom ka drvetu, kutijica preko 3 rupe Ø6 na donjoj kutiji, 2 × 3,5 × 25.
- Kabl DHT11 pravo gore po crnoj foliji do ekrana, u 3 kopče (lijepe se 3M trakom).
- Spoji po tabeli ispod i **testiraj prije zatvaranja**: ekran, radar (10 prilazaka, mirno stajanje, prazna soba 30 min), DHT11.

## 8. Poleđina

![Poleđina](renders/koraci/k08_poledjina.png)

- Iznutra mat crno. Okvir otvora iznutra (matice u ležišta), poleđina na kutiju sa 15 × 3 × 20.
- USB-C kabl kroz uvodnicu (ubacuje se sa strane kroz prorez), vezica kroz jezičak.

## 9. Poklopac i kačenje

![Kačenje](renders/koraci/k09_poklopac_i_kacenje.png)

- Poklopac sa 4 × M3 × 12. Kroz otvor 194 × 116 se dolazi do USB-C, BOOT/RESET i stezaljki; **ploča izlazi kroz otvor** bez skidanja poleđine (4 vijka stezaljki).
- Letvica na ogledalo: 4 × 4 × 50 kroz poleđinu u gornju kutiju. Odstojnici dole: 2 × 4 × 35, filc prema zidu.
- Letvica na zid po libeli (3 × 5 × 60), ogledalo spusti na nju.

---

## Povezivanje

Provjeri oznake na svojoj ploči, revizije se razlikuju.

| Senzor | Pin | Ploča | Napomena |
|---|---|---|---|
| HMMD | 3V3 / GND | 3V3 / GND (UART konektor) | 3,0–3,6 V |
| HMMD | **TX** | **GPIO44** (UART RX) | firmware čita udaljenost i pali ekran tek ispod ~1,2 m. Samo OT2 bi držao ekran upaljen dok god je neko u sobi |
| DHT11 | VCC / GND | 3V3 / GND (AD konektor) | |
| DHT11 | DATA | GPIO6 (AD konektor) | modul ima pull-up |
| USB-C | | USB port ploče | adapter 5 V / 3 A van rama |

Za flešovanje preko UART porta otkači HMMD TX ili flešuj preko USB porta.

## Savjeti za čist izgled

- LCD crna nije potpuno crna: u firmwareu pozadina **čisto crna** (#000), a osvjetljenje se gasi kad nikog nema. Tako se ivica ekrana ne vidi kroz ogledalo.
- Kutija je 2 mm uvučena: oboji je istom bojom kao lice ili mat crno, linija sjene tada izgleda kao detalj.
- Kabl niz zid: bijeli ili ravni, ili mini kanalica 10 × 10 do utičnice. Najčistije je utičnica iza ogledala.
