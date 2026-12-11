# Surface (TechMirror)

Pametno ogledalo: polupropusno staklo, iza njega ekran. Prvo ogledalo pravim za sebe, a kasnije, ako se pokaže dobro, custom ogledala za kupce.

## Status (2026-12-11)

| Oblast | Stanje |
|---|---|
| Hardver | Izabrano: **CrowPanel Advance 10.1" ESP32-P4** + pirolitičko staklo 50×70 cm (vidi ADR 0006). Opcija B (24" + Raspberry Pi 5) dolazi kasnije. Čeka se cijena stakla. |
| Softver | Plan i struktura repoa. Nema još firmware koda. |
| Biznis | Namjerno odloženo dok prvo ogledalo ne radi. |

## Gdje je šta

```
docs/
  hardver/        izbor komponenti, BOM, optika stakla i ekrana
  odluke/         ADR zapisi: šta smo odlučili i zašto
  softver/        arhitektura, moduli, config/MQTT format, plan faza
  istrazivanje/   postojeći projekti i proizvodi, potencijal
  biznis/         prazno namjerno, radi se na kraju
firmware/esp32-p4/   ESP-IDF + LVGL firmware (opcija C)
platform-linux/      Raspberry Pi verzija (opcija B), kasnije
config/              zajednička JSON šema i profili (važi za C i B)
hardware/            okvir (CAD) i šema povezivanja
```

## Početak čitanja

1. [docs/hardver/README.md](docs/hardver/README.md): šta kupujemo
2. [docs/odluke/README.md](docs/odluke/README.md): ključne odluke
3. [docs/softver/plan-faza.md](docs/softver/plan-faza.md): redoslijed rada
