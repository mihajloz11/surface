# Moduli (widgeti)

## v1: za mene

| Modul | Izvor | Napomena |
|---|---|---|
| Sat + datum | SNTP | srpski nazivi dana i mjeseci, 24h |
| Prognoza (sada + 3 dana) | MET Norway | ikonice kao LVGL slike, atribucija u ćošku |
| Unutrašnja temp/vlaga | SHT31 | korisno za kupatilo |
| Kalendar (danas + sutra) | ICS link | max 5 događaja |
| Poruka / podsjetnik | config ili MQTT `notify` | |
| Prisustvo | LD2410C | gasi/pali ekran, nije vidljiv widget |
| Auto osvjetljenje | BH1750 | mapiranje lux → PWM, sa min/max iz configa |

## v2: kad se pravi za druge

- Home Assistant entiteti preko MQTT-a (svjetla, alarm, temperatura po sobama)
- Vijesti / kursna lista / gradski prevoz Beograd (ako postoji otvoren izvor)
- Više rasporeda (jutro / veče) po satu ili po prisustvu
- Brendiranje: logo kupca na boot ekranu, boje akcenta

## Ne radimo

- Touch (ne radi kroz staklo)
- Kamera i prepoznavanje lica (rupa u premazu, privatnost, komplikacija)
- Glasovni asistent u v1
