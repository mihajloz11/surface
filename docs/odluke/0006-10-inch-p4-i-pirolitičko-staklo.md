# 0006: 10.1" CrowPanel P4 i pirolitičko staklo 50×70

**Status:** prihvaćeno 11.12.2026. kao izmjena veličine ekrana i stakla iz [0001](0001-start-sa-opcijom-c.md). Za prvi prototip kasnije je usvojen [plan sa Waveshare 7" i Stopsolom](../plan/Surface-plan-kupovine.md).

## Kontekst

Prvo ogledalo je za sobu, standardne veličine 50×70 cm, sa ekranom samo u jednoj zoni i drvenim ramom koji radi stolar. Na 50×70 je 7" zona (~15×9 cm) premala, što se vidi i na fotkama gotovih build-ova.

## Odluka

- Ploča: **Elecrow CrowPanel Advance 10.1" ESP32-P4** (1024×600 IPS, 400 nita, $53.90–60.45). Zona ~222×130 mm.
- Staklo: **pirolitičko polupropusno 5 mm, 50×70**, ne folija. Mihajlo želi izgled pravog proizvoda od prve verzije.

## Posljedice

- Firmware ostaje ESP32-P4 + MIPI DSI + LVGL, ista rezolucija kao 7" P4. Mijenja se samo BSP (pinovi, backlight).
- Budžet: bez stakla ~85–100 €, sa staklom vjerovatno 120–150 €. Staklo je jedina nepoznata stavka.
- Ram mora imati falc ≥35 mm i skidivu zadnju ploču.
