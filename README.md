# Surface

Pametno ogledalo: polupropusno staklo, iza njega ekran. Prvo ogledalo pravim za sebe, a kasnije, ako se pokaže dobro, custom ogledala za kupce.

## Prvi prototip (2026-12-13)

| Oblast | Stanje |
|---|---|
| Hardver | **Waveshare ESP32-S3-LCD-7** sa ugrađenim kontrolerom, postojeći HMMD i DHT11. Za format 50 × 70 cm prvo se proba sivi Stopsol 4 mm. |
| Nabavka | Ekran je 3.990 RSD na provjeri 13.12.2026. Otvorene su cijene gotovog stakla i rama te potvrda propusnosti. |
| Softver | Arhitektura i BSP napomene. Prvi korak je Waveshare demo i odvojena proba senzora. |

## Gdje je šta

```
docs/
  hardver/        izbor komponenti, BOM, optika stakla i ekrana
  odluke/         ADR zapisi: šta smo odlučili i zašto
  softver/        arhitektura, moduli, config/MQTT format, plan faza
  istrazivanje/   postojeći projekti i proizvodi, potencijal
  biznis/         biznis plan, cijene i trošak izrade
firmware/            BSP napomene i plan ESP-IDF + LVGL
platform-linux/      Raspberry Pi verzija (opcija B), kasnije
config/              zajednička JSON šema i profili (važi za C i B)
hardware/            okvir (CAD) i šema povezivanja
```

## Početak čitanja

1. [Spisak za kupovinu (PDF)](docs/plan/Surface-kupovina.pdf) i [plan sastavljanja (PDF)](docs/plan/Surface-plan-kupovine.pdf)
2. [Detaljni plan](docs/plan/Surface-plan-kupovine.md), [inventar](docs/plan/Surface-inventar.md) i [poređenja s izvorima](docs/plan/Surface-istrazivanje.md)
3. [Odluke o arhitekturi](docs/odluke/README.md) i [plan softverskih faza](docs/softver/plan-faza.md)
