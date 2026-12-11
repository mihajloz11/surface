# 0001: Start sa opcijom C, B kasnije

**Status:** prihvaćeno (2026-12-11)

## Kontekst
Prvo ogledalo je lično, budžet treba da bude mali, a kasnije možda prodaja. Ponuđene su A (prototip sa folijom), B (24" + Pi 5) i C (7" ESP32-P4).

## Odluka
Krećemo od C: Elecrow CrowPanel Advance 7" ESP32-P4 + LD2410C + SHT31 + BH1750 + pirolitičko staklo 5 mm.

## Dopuna
Ploča je kasnije promijenjena u CrowPanel Advance 10.1" ESP32-P4, a staklo u 50×70 cm (ADR 0006). Platforma (ESP32-P4, bez Linuxa) ostaje ista, pa ostatak ove odluke važi.

## Posljedice
- Firmware je ESP-IDF/C, bez Linuxa. MagicMirror otpada za C.
- Staklo, senzori i config format biraju se tako da se prenesu na B.
- B se radi kao druga platforma u `platform-linux/` kad C radi stabilno.
