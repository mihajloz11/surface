# 0003: Zajednički config i MQTT format za C i B

**Status:** prijedlog

## Kontekst
C (ESP32-P4) i B (Raspberry Pi) imaju potpuno različit kod. Ako config i poruke nisu isti, svaki kupac i svaka promjena se rade dvaput.

## Odluka
- **Config:** jedan JSON dokument po ogledalu, validiran šemom `config/schema/mirror-config.schema.json`. ESP ga čuva u NVS/LittleFS, Pi u fajlu. Profil kupca = jedan JSON u `config/profiles/`.
- **Izmjena configa:** web stranica koju servira samo ogledalo (`http://surface-xxxx.local`), sa telefona. Isti HTML/JS na obje platforme.
- **MQTT (opciono, samo za kupce sa smart home-om; ja ga nemam, pa nije u v1):**

| Tema | Smjer | Sadržaj |
|---|---|---|
| `surface/<id>/state` | ogledalo → | `{"online":true,"fw":"0.1.0","display":"on"}` (retained) |
| `surface/<id>/presence` | ogledalo → | `{"present":true,"distance_cm":80}` |
| `surface/<id>/env` | ogledalo → | `{"temp_c":22.4,"rh":41,"lux":120}` |
| `surface/<id>/display/set` | → ogledalo | `{"on":true,"brightness":70}` |
| `surface/<id>/config/set` | → ogledalo | djelimični config JSON |
| `surface/<id>/notify` | → ogledalo | `{"text":"Iznesi smeće","ttl_s":3600}` (isto što i ntfy poruka) |

Home Assistant MQTT discovery se dodaje preko ovih tema, bez posebnog koda za HA.

## Posljedice
- Šema je ugovor: firmware i Linux verzija se testiraju protiv istih primjera iz `config/profiles/`.
