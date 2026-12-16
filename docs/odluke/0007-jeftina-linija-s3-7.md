# 0007: Osnovna linija ESP32-S3 7", 10.1" P4 kao premium

**Status:** prihvaćeno (12.12.2026)

Odluka se odnosi na prodajnu liniju. Nabavka za prvi prototip je u [aktuelnom planu kupovine](../plan/Surface-plan-kupovine.md).

## Kontekst

Cilj je prodaja custom ogledala sa što većom maržom. Ploča od 10.1" P4 košta ~85 € sa carinom, što je previše za osnovni proizvod.

## Odluka

- Osnovna linija: **Guition ESP32-8048S070** (ESP32-S3 N16R8 + 7" IPS 800×480, bez touch-a), ~25–40 €, ispod carinske granice.
- Premium/veća ogledala: CrowPanel 10.1" ESP32-P4 ([0006](0006-10-inch-p4-i-pirolitičko-staklo.md)).
- Sopstveni PCB (S3 modul + goli panel) tek od ~20+ komada.

## Posljedice

- Firmware mora imati dva BSP-a (S3 RGB i P4 MIPI DSI). Arhitektura i config ostaju isti.
- S3: nema HW JPEG, RGB panel traži bounce buffer, 800×480.
- Kod se razvija na Mihajlovom S3 devkitu dok ploča ne stigne.
