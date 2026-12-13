# Staklo i ekran: optika

Za izabrani ekran i staklo pogledaj [plan prototipa](../plan/Surface-plan-kupovine.md) i [poređenje konkretnih premaza](../plan/Surface-istrazivanje.md). Omjeri i modeli ispod su pretpostavke ranije konfiguracije.

## Staklo

| Opcija | Kvalitet | Za šta |
|---|---|---|
| **Pirolitičko 5 mm (~70% refleksija / ~30% prolaz)** | ravno, ne grebe se, može kaljeno | proizvod, i C i B |
| Akril two-way 3–6 mm | lakši, ali se grebe i na većim formatima "talasa" odraz | samo mali formati |
| Obično staklo + folija | mjehurići, slabije izgleda | samo test |

Kod staklorezca tražiti "polupropusno / špijunsko staklo", pirolitičko, 5 mm.

## Šta to znači za ekran i UI

- Kroz staklo prođe ~30% svjetla. 400 nita CrowPanela postaje ~120 nita sa prednje strane. U sobi se čita, na direktnom suncu ne.
- **Pozadina UI-ja mora biti čisto crna (#000000).** Sve što nije crno vidi se kao siv pravougaonik kroz ogledalo (IPS glow).
- Tekst bijel ili vrlo svijetao, debeli fontovi, bez sivih gradijenata.
- Poleđina stakla zatamnjena svuda osim prozora ekrana, inače se vidi unutrašnjost okvira.
- **Touch kroz staklo ne radi.** Upravljanje: prisustvo (mmWave), telefon (web stranica), kasnije MQTT / Home Assistant.

## Senzor prisustva

PIR ne vidi kroz staklo, zato mmWave LD2410C. Treba ga testirati iza stvarnog stakla sa premazom prije konačne montaže.
