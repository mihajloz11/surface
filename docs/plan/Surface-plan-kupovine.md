# Surface — detaljni plan prvog prototipa

> **Zastarjelo od 23.12.2026.** Važi [Surface-plan.md](Surface-plan.md): Raspberry Pi 3, monitor i sivi Stopsol.

**Odluka od 13.12.2026.** Prvo ogledalo je 50 × 70 cm. Koristi Waveshare ESP32-S3-LCD-7 bez dodira (SKU 30406), postojeći HMMD i DHT11, te uzorak sivog Stopsola 4 mm prije narudžbe stakla po mjeri. Plan je za suh unutrašnji prostor.

[Kratki spisak za kupovinu (PDF)](Surface-kupovina.pdf) · [Redoslijed sastavljanja (PDF)](Surface-plan-kupovine.pdf) · [Inventar](Surface-inventar.md) · [Poređenja i izvori](Surface-istrazivanje.md)

## Nabavka

| Kada | Dio | Šta je poznato |
| --- | --- | --- |
| Za prvu probu | Waveshare ESP32-S3-LCD-7 | Malina314 je 13.12.2026. prikazivala jedan komad za 3.990 RSD. Pri uplati unaprijed s tada objavljenom dostavom od 350 RSD, ukupno 4.340 RSD. Ugrađen ESP32-S3, 7″ IPS, 800 × 480, 345 cd/m². Aktivna zona je oko 15 × 9 cm, a ploča bez dodira oko 164 × 97 mm. Provjeri stanje i dostavu pri kupovini. |
| Iz inventara | HMMD, DHT11, USB-C, jumperi, protoboard | HMMD budi ekran pri prisustvu, a DHT11 mjeri temperaturu i vlagu. Razvojni ESP32 i ESP32-S3 mogu poslužiti za odvojenu probu senzora. Provjeri da li USB-C kabl prenosi podatke za flešovanje. |
| Po potrebi | USB punjač | Koristi postojeći 5 V / 2 A ili jači na 5 V. Kao rezervna opcija je Malina314 USB-C 5 V / 3 A, 790 RSD na provjeri 13.12.2026. Provjeri PH/HY adaptere iz pakovanja prije kupovine dodatnih kablova. |
| Poslije optičke probe | Sivi Stopsol 4 mm, 500 × 700 mm | Europrofil navodi 4.640,40 RSD/m² s PDV-om, odnosno približno 1.624 RSD za 0,35 m² materijala. Tinis daje ponudu po upitu. Uporedi propusnost i cijenu gotovog komada sa sječenjem i obradom. |
| Poslije probe i mjerenja | Ram, crna maska, nosači i kačenje | Traži cijenu kad su poznate mjere ekrana i stakla. Uračunaj skidivu poleđinu, ventilaciju, podmetače, držače, vijke, rasterećenje kabla i okov za stvarni zid. |

**Orijentir je 5.614 RSD za ekran i materijal stakla.** Ukupan trošak zavisi od ponude za gotov komad, rama, pribora i dostave.

[Waveshare specifikacija](https://docs.waveshare.com/ESP32-S3-Touch-LCD-7) · [Ekran](https://malina314.com/proizvod/esp32-s3-7inch-display-nt/) · [Dostava Malina314](https://malina314.com/korisnicki-servis/nacini-isporuke/) · [Punjač](https://malina314.com/proizvod/strujni-adapter-napajanje-usb-tip-c-5v-3a/)

## Staklo i dobavljači

Upiti za propusnost vidljive svjetlosti, sječenje na mjeru, obradu ivica i cijenu poslati su 13.12.2026. Cijenu i propusnost vodi kao otvorene stavke dok dobavljači ne potvrde konkretan proizvod. Europrofil navodi dostavu stakla svojim vozilom ili preuzimanje u magacinu. Za jedan komad posebno provjeri minimalni obračun, trošak dostave i mjesto preuzimanja.

| Dobavljač | Kontakt | Lokacije |
| --- | --- | --- |
| [Europrofil](https://www.europrofil.rs/rs/tonirana-stakla/9919-staklo-4mm-stopsol-sivi), sivi Stopsol 4 mm, S01B0005546 | Web-prodaja 066 804 3031, webshop@europrofil.rs | Trgovačka 83 u Žarkovu, Cara Dušana 122 u Zemunu i Obrenovački drum 79D na Čukarici. |
| [Tinis](https://tinisco.com/proizvodi/stopsol-staklo), reflektujući Stopsol | Prodaja 011 347 17 05, lukak@tinisco.com | Narodnog fronta 6 i 8, Mali Mokri Lug, Beograd. Cerovac bb, Kragujevac. |

[Europrofil radnje](https://www.europrofil.rs/rs/radnje) · [Europrofil isporuka](https://www.europrofil.rs/rs/isporuka) · [Tinis Beograd](https://tinisco.com/lokacije/beograd) · [Tinis Kragujevac](https://tinisco.com/lokacije/kragujevac)

## Elektronika na stolu

1. Provjeri SKU, reviziju, priključke, adaptere i piksele. Napajaj preko USB-C sa 5 V i pokreni Waveshare demo na 800 × 480. Za flešovanje koristi USB-to-UART priključak uz odgovarajući položaj UART prekidača. Ako nema veze, provjeri kabl, port i BOOT/RESET.
2. Prvo provjeri senzore pojedinačno. HMMD se napaja na 3,3 V (raspon 3,0–3,6 V), a OT2 je digitalni izlaz za prisustvo. DHT11 iz inventara podržava 3,3 V. Provjeri oznake na stvarnim konektorima, koristi zajedničku masu i odspoji napajanje pri prevezivanju. BAT konektor ostaje slobodan.
3. Prema shemi Waveshare V1.2, AD konektor je na GPIO6. Za početnu probu testiraj HMMD OT2 tamo, a DHT11 zasebno na razvojnom ESP32. Za probu oba senzora na jednoj ploči razmotri DHT11 na GPIO6 i OT2 na UART2 RX (GPIO44) kao digitalni ulaz. UART1 i UART2 dijele UART0. Provjeri reviziju i položaj prekidača, pa za USB-to-UART flešovanje vrati UART1.
4. Ako DHT11 komplikuje povezivanje, HMMD može ostati na GPIO6, a temperatura i vlaga ići preko I²C. HTU21D je naveden kao moguća zamjena (Elektromodul, oko 400 RSD na ranijoj provjeri). U repozitoriju je takođe dokumentovana mogućnost s BME280. Prototip prvo koristi postojeći DHT11. Ako DHT11 daje nevažeća očitanja, provjeri kratke vodove i postojeći pull-up prije dodavanja otpornika.
5. Potvrdi rad oko sat uz Wi‑Fi i upaljen ekran, ponovno pokretanje nakon prekida struje, oporavak nakon prekida mreže i ponovno flešovanje. Ako ekran treperi ili se slika pomjera, kreni od fabričkog demoa i kratkog kabla. PCLK, RGB bounce buffer i PSRAM provjeri tek pri ponovljenoj grešci. Prikaži kad su očitanja zastarjela i kad vrijeme još čeka sinhronizaciju.

[Waveshare uputstvo](https://docs.waveshare.com/ESP32-S3-Touch-LCD-7/Instructions-For-Use) · [Shema](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-7/ESP32-S3-Touch-LCD-7-Sch.pdf) · [UART FAQ](https://docs.waveshare.com/ESP32-S3-Touch-LCD-7/FAQ) · [HMMD](https://www.waveshare.com/wiki/HMMD_mmWave_Sensor) · [DHT11](https://malina314.com/proizvod/dht11-temperature-humidity-sensor-senzor-temperatura-vlaznost/) · [HTU21D](https://elektromodul.rs/htu21d-senzor-za-temperaturu-i-vlaznost-modul-za/) · [Espressif RGB FAQ](https://docs.espressif.com/projects/esp-faq/en/latest/software-framework/peripherals/lcd.html)

## Optička proba, radar i ram

- Uzmi odrezak oko 20 × 15 cm. Ekran približi staklu uz ravnomjeran razmak i bez pritiska na LCD. Postavi mat crnu masku oko ekrana i ugasi pozadinsko osvjetljenje u mirovanju. Za sat koristi veliki svijetli tekst i čisto crnu pozadinu.
- Na planiranom mjestu i sa oko 1–2 m provjeri čitljivost, odraz lica, dupli odraz i vidljivost ivice ekrana iz ugla. Ponovi po danu i u mraku. Staklorezac potvrđuje stranu premaza za konkretno staklo.
- Počni sa HMMD iza ivice rama bez metala. Uporedi odaziv bez prepreke i sa planiranom letvicom. Probaj prilazak, mirno stajanje, odlazak, kretanje iza susjednog zida i smetnje od zavjesa, vrata, ventilatora ili ljubimaca. Kad smeta položaj, prvo pomjeri senzor, pa ponovo probaj domet i vrijeme zadržavanja.
- Staklo nose donji falc i mekani podmetači, a zadržavaju obložene klipse ili letvice. Ekran i PCB imaju odvojene nosače ili distancere, uz mekani odstojnik oko bezela. Staklo od 4 mm u ovoj mjeri teži oko 3,5 kg, a od 6 mm oko 5,25 kg prije rama. Izvagaj čitav sklop i odaberi kačenje i tiple za stvarni zid.
- Izmjeri stvarni panel, priključke i radijus savijanja kabla prije rezanja rama. Planiraj pristup USB-u, BOOT/RESET-u i skidivoj poleđini. Izvedi zaštićen prolaz za USB-C s rasterećenjem, donji i gornji otvor za vazduh i slobodan prostor oko Wi‑Fi antene. DHT11 smjesti uz otvor za sobni vazduh, dalje od toplote ekrana i ploče. Mrežni adapter ostaje izvan rama.
- Završni prolaz uključuje deset prilazaka, mirovanje, odlazak i najmanje 30 minuta prazne prostorije. Poslije dnevne i noćne probe ostavi privremeno zatvoren sklop da radi nekoliko sati prije kačenja. Za vlažan prostor posebno riješi kućište i bezbjednu instalaciju.

[Referentni kućni projekat](https://community.home-assistant.io/t/smart-mirror-with-ha-openhasp-a-7-display-powered-by-esp32/696095) · [Pilkington montaža ogledala](https://www.pilkington.com/en/gbl/news/articles/top-tips-for-installing-glass-mirrors) · [Materijali ispred radara](https://files.seeedstudio.com/wiki/60GHzradar/Seeed_Studio_MMWave_Sensor-Case_Design.pdf)
