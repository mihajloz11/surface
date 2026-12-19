# Surface V2 — koncept za 15,6″ HDMI monitor i Raspberry Pi

Dva 3D sklopa pripremljena za pregled u Orreryju. V1 je postojeći CAD (GLB) sa grupisanim dijelovima. V2 je novi koncept rasporeda sa odvojivim dijelovima.

- `SurfaceOriginal.usdz` / `.glb`: postojeći sklop za ESP32-S3 i 7″ ekran.
- `SurfaceImproved.usdz` / `.glb`: koncept 500 × 700 mm stakla, rama 548 × 748 × 65 mm, 15,6″ HDMI monitora i Pi 3 B, dvije vertikalne LED trake, svjetlosna maska i servisna poleđina.
- `SurfaceImprovedPreview.png`, `SurfaceImprovedRear.png`: prednji i zadnji konceptualni prikaz. Grafika na ekranu je ilustrativna.

V2 je namijenjen odabiru konstrukcije, položaja dijelova i planiranju nabavke. Kućište polovnog monitora je procijenjeno na 360 × 225 × 15 mm. Stvarna oznaka, optika, vanjske mjere, konektori, dubina montaže i LED profil moraju se potvrditi prije izrade proizvodnog CAD-a. Model predviđa 6 mm staklo, uz prilagođavanje držača za 4 mm staklo po izboru.

LED trake imaju aluminijumski profil i difuzor, dužine približno 650 mm po strani. Postojeći HMMD radar može pokretati postepeno buđenje ekrana i PWM osvjetljenja. Potrebno je odabrati konkretan niskonaponski LED sklop i izmjeriti uticaj osvjetljenja na čitljivost ekrana.

Ponovni izvoz iz direktorijuma `3D model`:

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b -P v2/build_orrery_models.py -- GLB/surface_sklop.glb v2
```
