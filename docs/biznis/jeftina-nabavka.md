# Najjeftinija nabavka za prodajni komad

Stanje 22.12.2026. Kurs: 1 € = 117,75 RSD = 1,95583 KM, 1 $ = 109,16 RSD. **[P]** je moja procjena. Ništa nije naručeno.

## Zaključak

**Najjeftiniji komad koji ima smisla je oko 126 € umjesto 235 €.** Ušteda dolazi od stakla i rama. AliExpress je ne donosi: ista ploča iz Kine je do vrata skuplja nego u Malini.

| Odakle ušteda | Sad (RSD) | Jeftino (RSD) | Ušteda | Udio |
|---|---:|---:|---:|---:|
| Staklo: MirroView → sivi Stopsol 4 mm | 9.940 | 2.500 | 7.440 RSD (63 €) | 58% |
| Ram: hrast kod stolara [P] → jela, praviš sam [P] | 8.000 | 3.080 | 4.920 RSD (42 €) | 38% |
| Elektronika: izbaciti DHT11 | 6.069 | 5.629 | 440 RSD (4 €) | 3% |
| Štampa bez kutije za DHT11 [P] | 650 | 600 | 50 RSD | <1% |
| HDF, šrafovi, maska [P] | 3.000 | 3.000 | 0 | 0 |
| **Ukupno** | **27.659** | **14.809** | **12.850 RSD (109 €)** | |

Ram koji praviš sam traži oko 3 sata više [P]. Uz 10 €/h iz [biznis plana](biznis-plan.md) to je 30 €, pa je stvarna ušteda na ramu oko 12 €. Isplati se za prve komade, ne za 8 mjesečno.

## Pobjednik: korpa za jeftini model

| Stavka | Gdje | RSD |
|---|---|---:|
| Waveshare ESP32-S3-LCD-7, bez dodira | [Malina314](https://malina314.com/proizvod/esp32-s3-7inch-display-nt/), 1 na stanju | 3.990 |
| Radar HMMD | [Malina314](https://malina314.com/proizvod/human-micro-motion-detection/), 4 na stanju | 359 |
| Adapter 5 V / 3 A, naveden CE i GS | [Malina314](https://malina314.com/proizvod/strujni-adapter-napajanje-usb-tip-c-5v-3a/), 15 na stanju | 790 |
| Ugaoni USB-C produžni | [Malina314](https://malina314.com/proizvod/usb-c-extension-cable-b/) | 490 |
| Sivi Stopsol 4 mm, 500×700, obrađene ivice | Euro-Profil, ponuda iz decembra, obnoviti | 2.500 |
| Jela 45×45 mm, 2 letve po 2 m | [Oluk.rs](https://www.oluk.rs/drvena-kvadratna-letvica-e17-45x45mm), 1.190 po komadu | 2.380 |
| Bajc, lak, ljepilo, brusni papir [P] | gvožđara | 700 |
| HDF 750, PETG 600, šrafovi i traka 1.250, crna maska 1.000 [P] | gvožđara | 3.600 |
| **Ukupno** | | **14.809 (126 €)** |

Dostava do tebe nije uračunata. Za prototip su radar i DHT11 već kupljeni.

## Zašto ne ploča sa AliExpressa

Cijene su iz pretrage AliExpressa sa Srbijom kao odredištem, 22.12. Stranice pojedinačnih oglasa su tražile CAPTCHA provjeru, pa **dostava, tačna varijanta i eventualno uračunat PDV nisu potvrđeni**. Računam da PDV nije uračunat i da je dostava 0, što ide u korist AliExpressa.

| Ploča | Oglas | Do vrata, Srbija | Do vrata, BiH |
|---|---:|---:|---:|
| **Waveshare 7″, Malina314** | 3.990 | **3.990** | nije provjereno |
| [Waveshare 7″, 54 prodata](https://www.aliexpress.com/item/1005009330285008.html) | 4.155 | oko 5.340 | oko 4.640 |
| [Guition 8048S070, 49 prodatih](https://www.aliexpress.com/item/1005008500705188.html) | 4.055 | oko 5.220 | oko 4.540 |
| Guition, najniža cijena viđena 11.12. (novi kupac, jednom) | 2.925 | oko 3.860 | oko 3.410 |

Obračun za Srbiju: cijena + 20% PDV + [200 RSD pregled i 150 RSD deklaracija](https://n1info.rs/biznis/aliexpress-paketi-srbija-novi-troskovi/). Provizija za uplatu dolazi povrh toga. Za BiH: cijena + [8 KM pošti](https://uvoz.ba/carina-na-pakete), iznos je iz cjenovnika za 2022.

**Guition nije besplatna zamjena.** Ploča je [181×108 mm](https://www.espboards.dev/esp32/cyd-esp32-8048s070/), a naš nosač je za 164×97 mm. Trebaju novi nosač ekrana, drugi raspored žica za radar i drugi BSP, oko 1 do 2 dana rada [P]. Prednost joj je što osvjetljenje ide preko GPIO2, pa se može prigušiti. Ostaje rezerva ako Malina nema ploču.

**Goli panel otpada.** Sedmoinčni 800×480 bez elektronike je na istoj pretrazi bio 2.105 do 3.455 RSD, pa se ne isplati.

**Temu nisam mogao provjeriti.** Traži prijavu prije prikaza rezultata.

### Ostala elektronika

| Dio | AliExpress | Preporuka |
|---|---:|---|
| Radar LD2410C | od [220 RSD](https://www.aliexpress.com/item/1005005047841163.html) + PDV i takse | HMMD iz Maline za 359 RSD, bez čekanja i bez izmjena |
| Temperatura GXHT30 | od [117 RSD](https://www.aliexpress.com/item/1005013437182658.html) + PDV i takse | Izbaciti iz jeftinog modela. Vanjska prognoza ostaje, senzor može biti dodatak. |
| Ugaoni USB-C kabl | od [327 RSD](https://www.aliexpress.com/item/1005004357769641.html) + PDV i takse | Malina, 490 RSD |
| **Adapter 220 V** | ne gledati | **Nikad sa Temua ili AliExpressa** |

Na adapteru se ne štedi. U [testu evropskih potrošačkih organizacija](https://choice.com.au/babies-and-kids/articles/eu-consumer-groups-flag-multiple-safety-failures-on-temu-and-shein) je 17 USB punjača sa Sheina i Temua imalo ozbiljan rizik od požara, a potpuno ispravan je bio po jedan sa svake platforme. Ovaj adapter ide u tuđu kuću uz drveni ram, i ti odgovaraš za njega. Uz svaku seriju traži deklaraciju o usaglašenosti i račun.

## Carina kad se uvozi za prodaju

**Srbija: pravilo za male pakete ne važi za firmu.**

- Za fizičko lice, za svoje potrebe: do 50 € samo PDV 20%, preko 50 € još [10% carine](https://genge.rs/vodici/carina-pdv-paketi-inostranstvo-srbija).
- Po tom pravilu se ne može uvoziti roba [za dalju prodaju](https://carinskiterminal.com/vodic/carina-na-pakete/). Dijeljenje serije na više privatnih paketa zato nije rješenje, a nemaš ni račun na firmu.
- Firma i preduzetnik predaju [redovnu deklaraciju (JCI)](https://www.carina.rs/upload/media/2020/12/1/48454/POSTA_lat.pdf). To objašnjenje Uprave carina je iz 2013, pa ga potvrditi kod špeditera. Jedan [cjenovnik za uvozno carinjenje](https://djlogistic.net/cenovnik/) je 6.500 RSD + PDV, odnosno 7.800 RSD po pošiljci.
- Paušalac nije u PDV-u, pa mu je tih 20% čist trošak. Stopa carine zavisi od tarifnog broja, zato računam 0 do 10%.

| Serija ploča po 4.055 RSD | Po komadu sa svim |
|---|---:|
| 5 komada | 6.430 do 6.910 RSD |
| 10 komada | 5.650 do 6.130 RSD |
| 20 komada | 5.260 do 5.740 RSD |

**Granica isplativosti:** za 10 ploča kineska cijena sa dostavom mora biti ispod oko **2.430 RSD (22 $)** po komadu uz 10% carine, ili 2.675 RSD (24,5 $) bez carine. Iznad toga je Malina jeftinija.

**BiH: do 300 KM po pošiljci nema carine ni PDV-a.** [Odluka, član 24](https://www.uino.gov.ba/portal/wp-content/uploads/PROPISI/3_Carina/4_Odluke/B/B-11-Odluka-o-uslovima-oslobadjanja-uvoznih-i-izvoznih-dazbina-sl-glasnik-24-18-17-04-18-B.pdf) govori o primaocu u BiH i ne pominje da mora biti fizičko lice. Potvrdu za robu za prodaju tražiti od UIO, posebno za česte pošiljke. [Namjerno dijeljenje narudžbe](https://superinfo.ba/temu-shein-i-aliexpress-kada-paket-iz-kine-u-bih-placa-carinu-i-pdv/) može napraviti problem. To koristi samo partneru koji sklapa u BiH, jer bi prenos ploča u Srbiju opet bio uvoz.

## Šta se gubi na jeftinijem modelu

| Zamjena | Posljedica | Presuda |
|---|---|---|
| Stopsol umjesto MirroView | Odraz 34% umjesto 65% po tehničkim listovima. Ogledalo je tamnije. Tačan premaz ponuđenog stakla nije potvrđen. | Samo ako prođe probu jedno pored drugog |
| Jela umjesto hrasta | Mekša, lakše dobije udubljenje, vide se čvorovi | U redu ako u ponudi piše "jela", nikad "hrast" |
| Bez DHT11 | Nema sobne temperature. Treba izbaciti polje iz ekrana i rupe iz donje letve. | U redu |
| Jeftin adapter | Rizik od strujnog udara i požara | **Ne** |

**Proba B za isti novac:** obično providno staklo sa reflektujućom folijom na poleđini. Staklo je [1.702 RSD/m²](https://europrofil.rs/proizvod/staklo-4mm-providno-300), folija sa ugradnjom [oko 25 €/m²](https://zatamnjivanjestakala.rs/cenovnik), pa komad izlazi oko 2.500 RSD uz obradu ivica [P]. Folija sa oko 20% propusnosti po listu proizvođača odražava oko [65%](https://armolan.eu/mediafiles/tec_de/armolan-premium-sonnenschutzfolie-r-silver-interior.pdf), što je na papiru bliže MirroViewu nego Stopsol. Raniji pregled je za istu foliju zapisao 57%, pa broj uzeti okvirno. Rizici su prašina, mjehurići i talasast odraz. Ako mali uzorak izgleda čisto, ovo zamjenjuje Stopsol.

## Kako to mijenja cijene u planu

| € | Standard sad | Standard bez DHT11 | **Osnovni** |
|---|---:|---:|---:|
| Staklo i ram | MirroView, hrast | MirroView, hrast | Stopsol, jela |
| **Prodajna cijena** | **550** | **550** | **390** |
| Materijal | 234 | 231 | 126 |
| Pakovanje i dostava [P] | 25 | 25 | 25 |
| Garancija 8% [P] | 44 | 44 | 31 |
| Reklama po kupcu [P] | 75 | 75 | 75 |
| **Ostaje** | **172** | **175** | **133** |
| Sati izrade [P] | 8 | 8 | 11 |
| Ostaje po satu, prije fiksnog troška | 21,5 | 21,9 | 12,1 |

"Standard sad" je broj iz biznis plana. Tačan zbir današnjih stavki je 235 €, razlika je zaokruživanje i 100 RSD ispravljenih u [cijene.md](cijene.md).

**Preporuka: standard ostaje 550 €, a "Osnovni" se dodaje za 390 €.** Osnovni zamjenjuje raniju ideju Stopsol modela od 490 €. Na 350 € od njega ostaje 96 €, pa ispod 390 € ne ići.

Jeftiniji model zarađuje manje, i po komadu i po satu. Četiri osnovna mjesečno, poslije 180 € fiksnog troška, ostavljaju oko 352 € za 44 sata. Četiri standardna ostavljaju 508 € za 32 sata. Osnovni zato služi za ljude kojima je 550 € previše, ne kao glavni proizvod.

## Redoslijed

1. **Malina314:** pitati cijenu i rok za 5 i 10 ploča SKU 30406. Na stanju je jedna, pa je to veći rizik od cijene.
2. **Euro-Profil:** obnoviti ponudu od 2.500 RSD i tražiti uzorak. Uporediti ga sa folijom i MirroViewom.
3. **Stolar:** ista ponuda za hrast i jelu, za 1, 5 i 10 ramova. Ako je jela ispod oko 6.600 RSD, ne isplati se da ram praviš sam (3.080 RSD materijal + 3 h × 10 €).
4. **Zorić:** cijena MirroViewa za 5 i 10 komada. Svakih 1.000 RSD manje je 8,5 € više po standardnom komadu.
5. Uvoz iz Kine otvoriti ponovo tek uz ponudu ispod 22 $ po ploči sa dostavom i narudžbu od bar 10 komada.
