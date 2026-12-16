# Surface 50 × 70: 3D model ogledala

Kompletan sklop: drveni ram od 4 letve, staklo 500 × 700 × 4 mm, Waveshare ESP32-S3-LCD-7 (SKU 30406, bez touch-a), radar HMMD, DHT11, poleđina, kačenje i svi 3D-print držači. Model je parametarski (build123d + OpenCASCADE), sve mjere su u [`src/spec.py`](src/spec.py).

![Sprijeda](renders/01_sprijeda.png)

| Pozadi | Bez poleđine | Rastavljeno |
|---|---|---|
| ![](renders/02_pozadi.png) | ![](renders/03_pozadi_bez_poledjine.png) | ![](renders/04_rastavljeno.png) |

## Fajlovi

| Folder | Šta je | Za šta |
|---|---|---|
| `STEP/surface_sklop.step` | cijeli sklop, imenovani dijelovi | **Fusion 360**, FreeCAD, Onshape, SolidWorks: otvara se kao normalan CAD (B-rep, ne mreža) |
| `STEP/print/`, `STEP/drvo/`, `STEP/kupljeno/` | svaki dio posebno | izmjene u Fusionu, slanje stolaru |
| `STL/*_xN.stl`, `3MF/*_xN.3mf` | dijelovi za štampu, `xN` = koliko komada | slicer (Bambu Studio, OrcaSlicer, Cura, PrusaSlicer) |
| `PDF/` | crteži letvi i poleđine | stolar |
| `DXF/poledjina_562x762.dxf` | kontura poleđine sa rupama | CNC / laser za HDF |
| `GLB/surface_sklop.glb` | lagani 3D pregled | pregledač, telefon, Blender |
| `src/` | izvorni model (Python) | promjena mjera i ponovni izvoz |
| `blender/sklapanje.py` | Blender animacija sklapanja u 14 koraka sa natpisima → `video/surface_sklapanje.mp4` + `.blend` | pregled šta je za šta |

**Fusion 360:** File → Open → `surface_sklop.step` (ili Upload u Data Panel). Dobiješ stablo komponenti sa istim imenima kao ovdje. STL ubacuješ samo kao mesh (Insert → Insert Mesh), za izmjene uvijek koristi STEP.

**Promjena mjere** (npr. staklo 6 mm, drugi položaj ekrana): izmijeni broj u `src/spec.py`, pa:

```bash
uv tool install cad            # jednom (text-to-cad, build123d)
cad server start
cad run src/exports.py         # STEP, STL, 3MF, GLB, DXF
cad run src/crtezi.py          # PDF crteži
cad model interference <id sklopa>   # provjera da se ništa ne sudara
```

## Video sklapanja

```bash
cd blender
/Applications/Blender.app/Contents/MacOS/Blender -b -P sklapanje.py -- ../GLB/surface_sklop.glb ../video BLENDER_EEVEE
```

Dijelovi ulijeću redom kojim se stvarno sklapa (ram, staklo, držači, ekran, senzori, poleđina, kačenje), uz natpis šta je koji dio. Na kraju se kamera okrene sprijeda, a staklo postaje ogledalo kroz koje svijetli ekran. `video/surface_sklapanje.blend` se otvara u Blenderu za izmjene kamere ili tempa.

## Kako je složeno (presjek od sobe ka zidu)

| z (mm) | Sloj |
|---|---|
| 0 do −6 | prednji rub letve (6 mm drveta) |
| −6 do −7 | filc / crna traka 1 mm |
| −7 do −11 | staklo 4 mm, premaz ka sobi |
| −11 do −12,1 | 3M VHB traka |
| −12,1 do −27,9 | nosač ekrana (crni rub 0,8 mm ispred LCD-a), LCD + PCB |
| −27,9 do −36,9 | 2 stezaljke preko EVA pjene |
| −41 do −45 | okvir servisnog otvora |
| −45 do −49 | poleđina HDF 4 mm |
| −49 do −67 | francuska letvica 18 mm (razmak od zida) |

Ram: spolja **572 × 772 × 45 mm**, lice letve 45 mm, vidljivo ogledalo **482 × 682 mm**, falc 10 × 39 mm. Šupljina iza stakla je 34 mm duboka. Težina ~8,5 kg (staklo 3,5, hrast ~2,9, HDF 1,5, ostalo).

Ekran je centriran po širini, **centar 215 mm iznad centra stakla** (gornja trećina, iznad lica). Lice LCD-a je 1,9 mm iza stakla, što ne pravi duplu sliku.

## 3D štampa

Materijal **PETG crni** (PLA omekša iza ogledala na suncu ili kod radijatora). Sve je modelovano u položaju za štampu, otvori fajl i štampaj kako stoji. Provjereno `cad model dfm --technology fdm --material petg --build-volume 220x220x250`: **svih 11 dijelova OK, bez potpora**, staje na 220 × 220.

| Dio | Kom | Postavke | Napomena |
|---|---:|---|---|
| `nosac_ekrana` | 1 | 0,2 mm, 3 zida, 25% | prednja strana dole, crni rub ispred LCD-a je 4 sloja. Utisni 4× M3 insert lemilicom |
| `stezaljka_ekrana` | 2 | 0,2 mm, 4 zida, 30% | rebro gore |
| `drzac_stakla` | 8 | 0,2 mm, 4 zida, 40% | prorez gore |
| `nosac_radara` | 1 | 0,2 mm, 3 zida, 20% | sjedište za ploču gore |
| `nosac_dht11` | 1 | 0,2 mm, 3 zida, 20% | otvorena strana gore |
| `okvir_otvora` | 1 | 0,2 mm, 3 zida, 25% | ležišta za matice gore |
| `poklopac_otvora` | 1 | 0,2 mm, 3 zida, 20% | |
| `uvodnica_usb` | 1 | 0,2 mm, 100% | prirubnica dole |
| `odstojnik_zid` | 2 | 0,2 mm, 3 zida, 20% | upuštenje gore |
| `kopca_kabla` | 6 | 0,2 mm, 100% | |
| `podmetac_stakla` | 2 | 0,2 mm, 100% | 1 mm, može i filc |

## Šrafovi, matice i sitnice

| Kom | Stavka | Gdje |
|---:|---|---|
| 4 | M3 heat-set insert, M3 × 5,7, rupa Ø4,0 (Ruthex ili sl.) | stubovi nosača ekrana |
| 4 | M3 × 10 imbus (ISO 7380 ili DIN 912) | stezaljke → nosač ekrana |
| 4 + 4 + 4 | M3 × 12, M3 matica DIN 934, M3 podloška | servisni poklopac + poleđina + okvir |
| 14 | vijak za drvo 3 × 16, ravna/upuštena glava | poleđina → ram |
| 8 | vijak za drvo 3,5 × 30 | držači stakla → zid falca (vodoravno) |
| 2 | vijak za drvo 3,5 × 25 | nosač DHT11 → donja letva |
| 4 | vijak za drvo 4 × 40 | letvica na ogledalu → kroz poleđinu u gornju letvu |
| 2 | vijak za drvo 4 × 35 | odstojnici → kroz poleđinu u donju letvu |
| 3 | vijak 5 × 60 + tipla 8 mm (za gips: odgovarajući anker) | letvica na zidu, **libela** |
| 8 | samoljepljivi filc ili EPDM 1,5 mm, 30 × 14 | stopa svakog držača stakla |
| ~2,5 m | samoljepljivi crni filc 10 × 1 mm | prednji rub ispred stakla |
| ~0,7 m | 3M VHB 12 mm (5952 / 4910) | nosač ekrana → staklo |
| 2 × 120 mm | EVA pjena 3 mm, 14 mm široka | ispod stezaljki |
| 1 | kablovska vezica 2,5 mm | uvodnica USB |
| 6 | komadi 3M dvostrane trake 20 × 12 | kopče kablova |
| 2 | filc podloške Ø20 | odstojnici prema zidu |
| — | mat crni sprej ili crna folija | poleđina stakla van ekrana, unutrašnjost rama, unutrašnja strana poleđine |
| 1 | USB-C kabl 2 m, ugaoni 90°, sa podacima | napajanje + flešovanje |
| 3 + 3 | žice: radar ~25 cm, DHT11 ~90 cm (dupont Ž/Ž ili PH2.0 kabl) | senzori → ploča |

## Za stolara

Crteži: `PDF/letva_gornja.pdf`, `PDF/letva_donja.pdf`, `PDF/letva_bocna_x2.pdf`, `PDF/poledjina.pdf`, i `DXF/poledjina_562x762.dxf`.

- 4 letve 45 × 45 mm, spoj pod 45°, ljepilo + 2 moždanika Ø8 po uglu (ili domino). Falc 10 × 39 mm sa zadnje strane, prednji rub 6 mm.
- **Gornja letva:** džep 26 × 26 mm, dubok 40 mm iz pozadine, na sredini. Ostaje **5 mm drveta** ispred radara. Kanal 8 × 6 mm od džepa do falca. 4 rupe Ø8 odozgo u šupljinu (x = ±60, ±100).
- **Donja letva:** 3 rupe Ø8 odozdo (x = +40, +80, +120) i 3 rupe Ø6 za DHT11 (x = −99, −90, −81, gledano sprijeda).
- Unutrašnjost falca mat crno. Spolja lak ili ulje **bez metalnih pigmenata** (radar mora da vidi kroz drvo).
- Poleđina HDF/šperploča 4 mm, 562 × 762, otvor 150 × 80 za servis, rupa Ø14 za kabl, iznutra crno.
- Francuska letvica: šperploča 18 mm, 420 × 60, jedna ivica pod 45°, prepolovljena po kosini (jedan dio na ogledalo, drugi na zid).

## Sklapanje

1. **Prije stolara:** izmjeri ekran šublerom (debljina LCD-a, ukupna debljina sa PCB-om, položaj aktivne zone i konektora) i upiši u `spec.py` ako se razlikuje (polja označena `MJERI`). Probaj radar kroz komad istog drveta debljine 5 mm.
2. Odštampaj dijelove, utisni 4 inserta u `nosac_ekrana` (lemilica ~220 °C).
3. **Staklo:** očisti zadnju stranu. Nosač ekrana ide na mjesto: gornja ivica prirubnice **75 mm od gornje ivice stakla**, centriran po širini (156 mm od bočnih ivica). Zalijepi masking trakom pravougaonik prirubnice 187 × 120 mm, ofarbaj ili oblijepi ostatak zadnje strane mat crno, skini masku.
4. VHB traka na prirubnicu, pritisni na staklo 30 s, ostavi par sati da se veže.
5. Ram licem na ćebe. Crni filc na prednji rub. 2 podmetača u donji falc, staklo premazom ka sobi u ram.
6. 8 držača stakla sa filcom ispod stope: prisloni uz zid falca, spusti na staklo dok filc ne pritisne lagano, zategni 3,5 × 30. Staklo ne smije da se pomjera, ali ne preteži.
7. LCD licem u nosač (crni rub preko ivice ekrana). Pjena na stezaljke, stezaljke preko PCB-a, 4× M3 × 10 lagano. Ako pjena ne dodiruje PCB, stavi još jedan sloj.
8. **Radar:** ploča u sjedište `nosac_radara` licem (antenom) gore, J2 igle ka vrhu rama. Žice kroz prorez, nosač u džep, žice kroz kanal u šupljinu.
9. **DHT11:** modul u `nosac_dht11`, senzor ka drvetu, žice kroz rupu na dnu. Nosač preko rupa Ø6 na donjoj letvi, 2× 3,5 × 25. Kabl uz lijevu stranu rama u kopčama do ekrana.
10. USB-C kabl kroz uvodnicu (kabl se ubacuje kroz prorez sa strane), vezica kroz jezičak.
11. **Test prije zatvaranja:** napajanje, ekran, radar kroz drvo (10 prilazaka, mirno stajanje, prazna soba 30 min), DHT11 očitanja.
12. Okvir otvora iznutra (matice u ležišta), poleđina 14× 3 × 16, poklopac 4× M3 × 12.
13. Letvica na ogledalu 4× 4 × 40 kroz poleđinu u gornju letvu, odstojnici dole 2× 4 × 35 sa filcom.
14. Letvica na zid po libeli, ogledalo spusti na nju.

Servis bez skidanja poleđine: skineš poklopac (4 šrafa) i imaš USB, BOOT/RESET i UART prekidač.

## Povezivanje

Prema `docs/plan/Surface-plan-kupovine.md` (korak 3) i shemi Waveshare V1.2. **Provjeri oznake na svojoj ploči prije spajanja**, revizije se razlikuju.

| Senzor | Pin senzora | Ploča | Napomena |
|---|---|---|---|
| HMMD | 3V3 | 3V3 (UART konektor) | 3,0–3,6 V |
| HMMD | GND | GND | |
| HMMD | OT2 | GPIO44 (UART RX) | digitalno prisustvo. Za flešovanje preko UART-a otkači OT2 ili flešuj preko USB porta |
| HMMD | TX / RX | ne spaja se | podešavanje jednom preko USB-TTL-a |
| DHT11 | VCC | 3V3 (senzorski/AD konektor) | |
| DHT11 | GND | GND | |
| DHT11 | DATA | GPIO6 (AD konektor) | modul ima pull-up |
| USB-C | | USB port ploče | adapter 5 V / ≥2 A van rama |

Rezerva iz plana: ako DHT11 pravi probleme, HMMD OT2 ide na GPIO6, a temperatura preko I²C (BME280 / HTU21D na I²C konektor). Ventilacija: zrak ulazi kroz rupe u donjoj letvi, izlazi kroz gornju; DHT11 je u svojoj kutiji preko ulaznih rupa, daleko od toplote ekrana.

## Šta je pretpostavka (izmjeri prije rezanja)

- Ploča ekrana 164 × 97 mm je iz Waveshare specifikacije. **Debljina (LCD 5,5 mm, ukupno 13 mm), aktivna zona 154,2 × 86 mm i njen pomak, položaj USB-C konektora** su procjena: Waveshare crtež nije bio dostupan odavde. Zidovi nosača drže samo LCD, PCB je slobodan sa svih strana, pa konektori ne smetaju gdje god da su.
- HMMD 20 × 20 mm je iz Waveshare wiki-ja, visina komponenti 3,5 mm je procjena.
- DHT11 modul 28 × 12,5 mm (najčešći plavi modul). Ako je tvoj drugačiji, promijeni `DHT_*` u `spec.py`.
- 5 mm drveta ispred radara: radi za suvo drvo, ali probaj na uzorku (plan to već traži).
- Staklo 4 mm (Stopsol). Za MirroView 6 mm promijeni `GLASS_T = 6.0`; šupljina ostaje 32 mm, sve staje.

## Provjere koje su urađene

- `cad model interference` na cijelom sklopu (44 dijela): nijedan dio se ne sudara.
- `cad model dfm` za FDM PETG na 220 × 220 × 250: svih 11 dijelova OK, bez potpora.
- Nije provjereno: čvrstoća (nije rađen FEA), tačni zazori na stvarnom ekranu (vidi pretpostavke), toplota u zatvorenom ramu (računato ~2–3 W, ventilacija gore/dole).

Model napravljen sa [text-to-cad](https://github.com/earthtojake/text-to-cad) (build123d / OpenCASCADE).
