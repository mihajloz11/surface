# 0005: Izvori podataka

**Status:** prijedlog

| Podatak | Izvor | Zašto |
|---|---|---|
| Vrijeme (sat) | SNTP + TZ `CET-1CEST,M3.5.0,M10.5.0/3` | bez ključa, radi svuda |
| Prognoza | MET Norway `locationforecast/2.0/compact` | besplatno i za komercijalnu upotrebu uz atribuciju i User-Agent sa kontaktom |
| Kalendar | ICS link (Google "tajna adresa u iCal formatu", Outlook, Apple) | bez OAuth-a, radi za sve provajdere |

Ne koristimo Open-Meteo jer je besplatni nivo samo za nekomercijalnu upotrebu, a ne želim mijenjati izvor kad krene prodaja.

## Rizik: ICS na mikrokontroleru
Google ICS sadrži sve događaje od početka, može imati više MB. Rješenje: streaming parser koji preskače stare događaje i čuva samo narednih 7 dana. Ako ni to ne bude dovoljno, mali proxy (Pi kod kuće ili serverless funkcija) koji vraća samo kratak JSON.
