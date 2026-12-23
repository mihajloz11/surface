# Surface 50 × 70: 3D model ogledala

Pametno ogledalo koje praviš sam: ram od **običnih letvi iz gvožđare**, staklo 500 × 700 mm, ekran iza stakla, radar i senzor temperature, sve držače štampaš (npr. u NTP-u).

![Sprijeda](renders/01_sprijeda.png)

**Uputstvo korak po korak, sa slikama: [SKLAPANJE.md](SKLAPANJE.md)**

## Ukratko

| | |
|---|---|
| Spolja | **586 × 786 × 60 mm** (+18 mm letvica do zida), ~8 kg |
| Vidljivo ogledalo | 486 × 686 mm |
| Ram | lice od letve **20 × 50** + kutija od letve **40 × 40**, sve na gering 45°, bez falca i bez stone testere |
| Spojevi | ljepilo + vijci samo sa zadnje strane, **sprijeda i sa strane se ne vidi nijedan vijak** |
| Ekran | Waveshare ESP32-S3-LCD-7 (ploča = mikrokontroler + ekran), u štampanom nosaču zalijepljenom VHB trakom na staklo |
| Senzori | radar HMMD iza 5 mm drveta gore, DHT11 u kutijici dole |
| Napajanje | zidni adapter 5 V / 3 A, kabl kroz poleđinu (baterija se ne isplati, vidi dole) |
| Štampa | 13 vrsta dijelova, 5 ploča 220 × 220, PETG crni, bez potpora |

![Presjek rama](renders/koraci/k03_ram.png)

## Zašto ovakav ram

Klasičan ram traži falc (žljeb za staklo) i rez pod 45° na debeloj letvi, a to se radi na stonoj testeri. Ovdje se ram slaže od **dva sloja običnih letvi**:

1. **Lice** (20 × 50): ono što vidiš sprijeda. Unutrašnja ivica prelazi 7 mm preko stakla.
2. **Kutija** (40 × 40): lijepi se iza lica, 2 mm uvučena od spoljne ivice (tanka linija sjene, izgleda namjerno). Staklo leži unutar kutije, uz lice, pa **falc nastaje sam**.

Kutija prelazi preko geringa lica i obrnuto, pa se uglovi međusobno ojačavaju. Vijci 4 × 50 idu iz zadnje ivice kutije u lice, a pokriva ih poleđina. Iznutra u svakom uglu je štampani ugaonik koji drži 90° dok se ljepilo suši. Sve što treba: gerung testera (ručna, kutija za kose rezove), bušilica, trakasta stega za ramove i ljepilo za drvo.

## Fajlovi

| Folder | Šta je |
|---|---|
| **[SKLAPANJE.md](SKLAPANJE.md)** | alat, spisak rezova, kupovina, 9 koraka sa slikama, povezivanje, test |
| **`za-stampu/ploce/`** | `ploca_1..5.3mf`: sve složeno na 220 × 220 sa tačnim brojem komada, samo otvoriš u sliceru |
| `za-stampu/STL/`, `za-stampu/3MF/` | isti dijelovi pojedinačno (`_xN` = koliko komada) |
| **`za-stolara/PDF/`** | 6 crteža: lice gornje/donje, lice bočno, kutija gornja, donja, bočna, poleđina |
| `za-stolara/DXF/` | poleđina 576 × 776 za CNC/laser (ako ne sječeš sam) |
| `STEP/surface_sklop.step` | cijeli sklop za **Fusion** (File → Open), FreeCAD, Onshape |
| `STEP/drvo`, `STEP/print`, `STEP/kupljeno` | svaki dio posebno |
| `GLB/surface_sklop.glb` | lagani 3D pregled (telefon, Blender) |
| `src/` | parametarski model (build123d), sve mjere u [`src/spec.py`](src/spec.py) |

Promjena mjere (npr. staklo 6 mm, druge letve): izmijeni broj u `src/spec.py`, pa:

```bash
uv tool install cad && cad server start     # jednom
cad run src/exports.py     # STEP, STL, 3MF, GLB, DXF
cad run src/crtezi.py      # PDF crteži
cad run src/ploce.py       # ploče za štampu
cad run src/koraci.py      # modeli za slike koraka
```

## 3D štampa

**PETG crni**, 0,2 mm sloj. Sve je modelovano u položaju za štampu, bez potpora (provjereno `cad model dfm`, FDM PETG, 220 × 220).

| Ploča | Šta je na njoj | Postavke |
|---|---|---|
| `ploca_1` | nosač ekrana + 2 stezaljke | 3–4 zida, 25–30% |
| `ploca_2` | okvir servisnog otvora | 3 zida, 25% |
| `ploca_3` | 8 držača stakla, nosač radara, nosač DHT11, uvodnica, 3 kopče, 2 podmetača | 4 zida, 40% |
| `ploca_4` | poklopac servisnog otvora | 3 zida, 20% |
| `ploca_5` | 4 ugaonika kutije, 2 odstojnika od zida | 4 zida, 40% |

**Zazori, da sve upadne bez turpije:** dio koji ide u drvo je 0,5 mm manji po strani (nosač radara Ø34 u rupu Ø35, uvodnica Ø13,5 u Ø14). Štampano u štampano i ploča u ležište: 0,25 mm po strani. Ivice koje prve ulaze imaju kosinu. Ako štampač štampa preširoko (provjeri kocku 20 mm), u sliceru uključi *XY hole compensation* −0,1 mm.

**Nosač ekrana štampaj tek kad izmjeriš ploču** (debljina, pomak aktivne zone). Sve ostalo i ram ne zavise od toga.

## Napajanje: adapter, bez baterije

Ploča troši **5 V × 450 mA ≈ 2,3 W** sa upaljenim ekranom ([Waveshare](https://docs.waveshare.com/ESP32-S3-Touch-LCD-7)). Ima priključak za jednu Li-ion ćeliju (≤ 2000 mAh), ali to je ~3 h ekrana. Realno ogledalo troši ~18 Wh dnevno, pa i power bank od 20.000 mAh traje ~3 dana i gasi se kad ploča zaspi. **Zidni adapter 5 V / 3 A**, kabl iz ploče kroz uvodnicu na poleđini, pa niz zid u razmaku od 18 mm iza ogledala. Adapter ima kabl 1,2 m: ako je utičnica nisko, treba produžetak (ugaoni USB-C, provjeri dužinu).

**Hlađenje:** 2,3 W je malo (kutija se zagrije < 1 °C). Zrak ulazi kroz 3 rupe Ø8 u donjoj kutiji, izlazi kroz 4 rupe Ø8 u gornjoj i kroz 13 proreza na poklopcu iza ploče. Rupe se vide samo odozgo i odozdo.

## Šta je pretpostavka (izmjeri prije štampe nosača ekrana)

- Ploča 164 × 97 mm je potvrđena. **Debljina (LCD 5,5 / ukupno 13 mm), aktivna zona 154,2 × 86 i položaj USB-C** su procjena. Ram ima mjesta za sklop ekrana do ~20 mm.
- HMMD 20 × 20 mm; visina komponenti 3,5 mm je procjena.
- DHT11 modul 28 × 12,5 mm (najčešći plavi). Drugačiji? `DHT_*` u `spec.py`.
- Letve 20 × 50 i 40 × 40: ako kupiš drugu dimenziju (npr. 18 × 48 ili 38 × 38), upiši u `spec.py` i ponovo izvezi, sve se pomjeri samo.
- Staklo 4 mm. Za 6 mm (MirroView) `GLASS_T = 6.0`, ram ostaje isti.
- **Ram ne zavisi od izbora ekrana.** Za 10,1" ili 15,6" se mijenja samo štampani nosač (otvor 486 × 686, šupljina 35 mm iza stakla).

## Provjere

- `cad model interference`: 50 dijelova, nijedan se ne sudara. Vijci nisu modelovani kao tijela, pa su rupe ručno provjerene: nijedan vijak poleđine nije na radaru, ispod letvice ni na ventilacionim rupama.
- `cad model dfm`, FDM PETG 220 × 220: svi dijelovi OK.
- Nije provjereno: čvrstoća (FEA), radar kroz tvoje drvo (proba na otpatku, korak 0 u uputstvu).

## Video sklapanja

`video/surface_sklapanje.mp4` (Blender, `blender/sklapanje.py`) pokazuje **prethodnu verziju rama** (jedna letva sa falcom). Novi ram je u slikama u [SKLAPANJE.md](SKLAPANJE.md); video se ponovo renderuje iz `GLB/surface_sklop.glb`.

Model napravljen sa [text-to-cad](https://github.com/earthtojake/text-to-cad) (build123d / OpenCASCADE).
