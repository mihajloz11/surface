# Moduli (widgeti)

Zahtjevi (Mihajlo, 2026-12-11): sat, vrijeme, kalendar, notifikacije, Spotify. Paljenje kad priđeš. Bez toucha. Kamera ne za početak. Gestovi i glas su "fora, ali ne mora". Nema smart home.

## v1: za mene

| Modul | Izvor | Napomena |
|---|---|---|
| Sat + datum | SNTP | srpski nazivi dana i mjeseci, 24h |
| Prognoza (sada + 3 dana) | MET Norway | ikonice kao LVGL slike, atribucija u ćošku |
| Unutrašnja temp/vlaga/pritisak | BME280 | korisno za kupatilo |
| Kalendar (danas + sutra) | ICS link | max 5 događaja |
| Notifikacije | [ntfy](https://ntfy.sh) tema (vidi ispod) | poruka sa telefona ili iz skripte se pojavi na ogledalu |
| Spotify "trenutno svira" | Spotify Web API | naslov, izvođač, omot. Samo prikaz u v1, kontrola kasnije |
| Prisustvo | mmWave (Waveshare HMMD ili LD2410C, OUT pin) | pali/gasi ekran kad priđeš, nije vidljiv widget |
| Noćni režim | sat + zalazak/izlazak sunca | računa se lokalno iz lat/lon (NOAA formula, bez mreže). Noću UI spušta svjetlinu teksta (siva umjesto bijele), pozadina ostaje crna |

### Notifikacije bez smart home-a
Pošto nema Home Assistanta, notifikacije idu preko ntfy: ogledalo je pretplaćeno na jednu tajnu temu, a poruku šalješ iz ntfy aplikacije na telefonu, curl-om ili iz bilo koje skripte/automatizacije (npr. Tasker, iOS Shortcuts). Besplatno, open source, može se kasnije hostovati na svom serveru. MQTT ostaje opcija za kupce koji imaju smart home.

Prosljeđivanje **svih** notifikacija sa telefona (Viber, WhatsApp...) traži posebnu Android aplikaciju i nije u v1.

### Spotify: realno ograničenje
Od februara 2026. Spotify developer mode traži **Premium nalog vlasnika aplikacije i najviše 5 korisnika po aplikaciji**, a prošireni pristup dobijaju samo registrovane firme sa 250.000+ mjesečnih korisnika ([Spotify blog](https://developer.spotify.com/blog/2026-02-06-update-on-developer-access-and-platform-security), [TechCrunch](https://techcrunch.com/2026/02/06/spotify-changes-developer-mode-api-to-require-premium-accounts-limits-test-users/)).
- Za tebe: radi, ako imaš Premium. OAuth se uradi jednom preko config stranice, ogledalo čuva refresh token.
- Za prodaju: ne skalira. Ili kupac pravi svoju Spotify dev aplikaciju (komplikovano), ili Spotify ostaje "lični" modul. Ne obećavati ga kupcima.

## v2: kad se pravi za druge

- Gestovi: provjeriti da li išta (APDS-9960, ToF) radi kroz premaz. Ako ne, mmWave samo za prisustvo.
- Glasovna kontrola: ESP32-P4 ima podršku za mikrofon i ESP-SR (wake word), ali to je ozbiljan posao. Tek posle stabilne v1.
- Više rasporeda (jutro / veče)
- MQTT / Home Assistant za kupce sa smart home-om
- Brendiranje: logo kupca na boot ekranu, boje akcenta

## Ne radimo

- Touch (ne radi kroz staklo)
- Kamera (nije potrebna za početak, traži rupu u premazu)
