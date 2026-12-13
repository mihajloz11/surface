# Surface — poređenja, izvori i ranije varijante

[Aktuelni plan prvog prototipa](Surface-plan-kupovine.md)

## Ekrani i kontroleri

| Opcija | Zabilježeni podaci | Uloga |
| --- | --- | --- |
| Waveshare ESP32-S3-LCD-7 | Malina314 3.990 RSD. 7″ IPS 800 × 480, 345 cd/m², uživo provjeriti čitljivost. Dokumentovano uključivanje i isključivanje pozadinskog svjetla. | Prvi prototip. Integrisana ploča je jednostavnija za napajanje i montažu. |
| Waveshare 7B bez dodira | 1.024 × 600, oko 235 cd/m² prema specifikaciji i postepeno zatamnjenje. Ranija provjera Malina314 pokazala je 4.399 RSD. | Rezerva kad je bitnija kontrola zatamnjenja, uz provjeru čitljivosti slabijeg panela kroz staklo. |
| Guition ESP32-8048S070N, bez dodira | 7″ 800 × 480, oko 181 × 108 mm. Svjetlina nije objavljena u provjerenom tehničkom listu. PWM preko GPIO2 na dokumentovanoj konfiguraciji, uz provjeru revizije. Oglas je prikazao 3.429 RSD za nove kupce s dostavom, oko 4.115 RSD ako se doda 20% PDV-a, prije naknada. | Ranija uvozna kombinacija. Priključci, pinovi i postavke displeja razlikuju se od Wavesharea. |
| Elecrow CrowPanel Advance 7″ S3 | 800 × 480, oglašenih 400 nita, oko 36,90 USD u ranijoj provjeri. | Kandidat ako treba drugi integrisani S3 ekran. |
| Elecrow CrowPanel Advance 10,1″ P4 | 1.024 × 600, oko 400 nita prema ranijem izboru, C6 za Wi‑Fi. Ranija cijena oko 53,90–60,45 USD prije dostave i uvoznih troškova. | Veća zona prikaza oko 22 × 13 cm i kasnija varijanta. |
| LAFVIN SPI 4″ | Oko 1.932 RSD plus dostava u ranijem oglasu. Zona oko 8,4 × 5,6 cm i neobjavljena svjetlina za taj primjerak. | Mala proba na postojećem S3. Zona je ograničena za 50 × 70 cm. |
| Raspberry Pi Zero 2 W ili Pi 5 | Gotov MagicMirror² ekosistem, ali treba poseban HDMI ekran i skladište. | Linux varijanta za kasnije, ako veći ekran opravdava trošak i vrijeme pokretanja. |

Obični ESP32 ostaje za probu senzora. ESP32-C3/C6 ima smisla kao zaseban senzorski čvor. ESP32-P4 je opcija za veći MIPI ekran ili obradu slike. Već kupljeni S3 je koristan i uz integrisani ekran jer omogućava odvojene probe.

[Waveshare 7″](https://docs.waveshare.com/ESP32-S3-Touch-LCD-7) · [Waveshare 7B](https://www.waveshare.com/wiki/ESP32-S3-Touch-LCD-7B) · [Guition tehnički list](https://www.guition.com/icms/upload/fb081940d6fc11f09850077a33e1404f/file/productmanager-productfile/662f1fc3b2014e9881b58a05bf1d182e/Directory/ESP32-8048S070%20Specifications-EN_1776242101065.pdf) · [Guition PWM i pinovi](https://lcdwizard.com/boards/sunton-8048s070) · [LAFVIN oglas](https://www.kupujemprodajem.com/kompjuteri-desktop/monitori/displej-lafvin-4-0-inch-tft-lcd-touch-display-480x320-spi/oglas/190219229)

## Goli 7″ RGB paneli za kasniju verziju

| Panel | Prethodna provjera | Tehnički podaci |
| --- | --- | --- |
| Innolux AT070TN94, 800 × 480 | 877 RSD + 1.032 RSD dostave na akciji, oko 1.909 RSD ukupno prije uvoznih troškova. Van akcije oglas je prikazivao 2.193 RSD za panel. | 400 cd/m² tipično i 320 minimalno za originalni primjerak. Minimalni DCLK 26,4 MHz, tipično 33,3 MHz. |
| Innolux AT070TN92 V.X | 848 RSD na akciji s besplatnom dostavom. Oko 1.823 RSD van akcije. | 250 cd/m² tipično. |

Za N32R16V razmatrana je proba RGB565 u DE režimu s linijama boje na GPIO4–18 i GPIO21, PCLK na GPIO2 i DE na GPIO1. HS i VS se u ovom režimu postavljaju prema specifikaciji panela. Ovo je skica za probu uz potvrdu pinova i revizije, naponskih domena i tajminga. Preskoči GPIO35–37 i GPIO47/48 na ovom modulu. Treba 50-pinski FPC adapter s korakom 0,5 mm, propisani redoslijed uključivanja logike i AVDD/VGH/VGL/VCOM te LED drajver konstantne struje. Datasheet TN94 navodi oko 9,3 V pri 180 mA za LED pozadinu. Espressif u jednom ograničenom testu navodi oko 22 MHz za RGB s octal PSRAM-om na 80 MHz. Izmjeri stabilnost stvarnog panela uz aktivni Wi‑Fi prije odluke.

[TN94 ponuda](https://www.aliexpress.com/item/1005003886053654.html) · [TN94 datasheet](https://cdn-shop.adafruit.com/datasheets/C2401_datasheet.pdf) · [TN92 ponuda](https://www.aliexpress.com/item/1005006911913726.html) · [TN92 specifikacija](https://catalogue.texim-europe.com/product/Display-and-Touch-Solutions/Display-Panels/TFT-LCD-Display/detail/AT070TN92-CMI) · [ESP-IDF RGB](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/lcd/rgb_lcd.html) · [ESP-IDF RGB FAQ](https://docs.espressif.com/projects/esp-faq/en/latest/software-framework/peripherals/lcd.html) · [Primjer napajanja LCD-a](https://www.ti.com/product/TPS65105)

## Izbor stakla

| Opcija | Kako se uklapa |
| --- | --- |
| Sivi Stopsol 4 mm | Prvi lokalni uzorak. Reflektujući fabrički premaz, ravna glatka površina i neutralnija nijansa od bronze. Europrofil javno navodi cijenu materijala, ali ne i propusnost konkretnog artikla. Tinis navodi srebrni Stopsol uz ponudu. Varijantu premaza uporedi prema tehničkim podacima ili uzorku. |
| Stopsol bronza 4 mm | Ista cijena materijala kod Europrofila. Topliji izgled i mogući pomak boje bijelog teksta. |
| Parsol sivi 4 mm | Oko 1.353 RSD materijala za 50 × 70 cm. Glatko tonirano staklo sa slabijim odrazom. |
| MirroView i MirroView 50/50 | U evropskom tehničkom listu standardni 4 mm ima 25% propusnosti i 65% refleksije na premazanoj strani. Varijanta 50/50 na 6 mm ima 35% propusnosti i 53% refleksije. Domaća prodaja pojedinačnog komada nije potvrđena. |
| MirroPane / Chrome | Porodica s različitim premazima. Pilkington navodi oko 2% za Chrome, 0,1% za Chrome Plus i 8% za Chrome Spy u 4 mm. Brojke pripadaju pojedinačnim varijantama. |
| Float + ogledalska folija | Ranija budžetska varijanta oko 2.000–2.500 RSD po okvirnoj procjeni. Mjehurići, talasi i nijansa mogu pokvariti odraz. |
| Akrilno polupropusno ogledalo | Lakše, uz veći rizik od grebanja ili krivljenja na 50 × 70 cm. |
| Obično ogledalo, Lakobel i Satinato | Obično ogledalo i Lakobel zaklanjaju ekran. Satinato rasipa svjetlost i umanjuje oštrinu prikaza. |

Iz Srbije su provjereni Europrofil i Tinis. Vial NR u Čačku nudi sivi ili providni reflektujući Stopsol uz obradu. Lukvel u Beogradu navodi Mirror Overlay, a prodaja samog stakla i cijena za ovu mjeru su neprovjerene. Glasmik u Beogradu izlistava varijante Mirrorpane koje treba razlikovati od namjenskog MirroViewa. Raniji imenik za uzorke u Beogradu sadrži Staklo Toma, Staklopan Plus 11 i Muš. Raspoloživost materijala kod tih radnji nije potvrđena.

Kod 345 cd/m² ekrana, teoretski prolaz od 20–30% znači približno 69–104 cd/m² doprinosa samog ekrana prije odraza prostorije. Odraz, ugao, ambijentalno svjetlo i maska utiču na čitljivost. Referentni kućni projekat s drugim 7″ ESP32 ekranom koristio je različito hromirano staklo deklarisano na 8%. To je primjer načina sastavljanja, uz odvojenu provjeru našeg panela i stakla.

[Europrofil katalog](https://www.europrofil.rs/files/files/erp/attributes/Tonirana_stakla.pdf) · [Stopsol bronza](https://www.europrofil.rs/rs/tonirana-stakla/9917-staklo-4mm-stopsol-bronza) · [Parsol sivi](https://www.europrofil.rs/rs/tonirana-stakla/9913-staklo-parsol-4mm-sivi) · [MirroView podaci](https://www.brigla-shop.de/media/pdf/fc/87/6d/Pilkington_MirroView_Brochure.pdf#page=3) · [Chrome podaci](https://www.pilkington.com/-/media/cb0d840246614933ac466c91454fc963.pdf#page=2) · [Vial NR](https://vialcacak.rs/proizvodnja-stakla/stopsol-staklo-reflektujuce/) · [Lukvel](https://www.lukvel.rs/mirrorvision-ogledalo-ekrani/mirorrekrani/product/) · [Glasmik](https://glasmik.com/sr@latin/shop/category/staklo-ogledala-polupropusna-ogledala-21714) · [Stakloresci](https://www.planplus.rs/palilula-beograd/stakloresci) · [Kućni projekat](https://community.home-assistant.io/t/smart-mirror-with-ha-openhasp-a-7-display-powered-by-esp32/696095)

## Ranija korpa od 12.12.2026.

Prije potvrde da Malina314 ima Waveshare i provjere inventara, razmatrani su Guition bez dodira s AliExpressa, dva LD2410C za probu i rezervu, SHT31 za temperaturu i vlagu, BH1750 za osvjetljenje, JST 1,25 mm kablovi i ugaoni USB-C. Ranije računice za uvoz bile su oko 4.820 RSD za ploču i 2.320 RSD za senzore i kablove. Procjena za domaće sitnice bila je 2.150–3.050 RSD, a za staklo 3.500–6.000 RSD bez potvrđene ponude. Tadašnji ukupni orijentir bio je oko 110–140 € bez rama.

Razmatrana je i narudžba u BiH s procijenjenom razlikom oko 14 € u staroj korpi. Procjene dostave, akcijske cijene i troškovi uvoza zadržani su kao istorija odluke. Za novu narudžbu provjeri pravila i cijenu koja se prikazuje na naplati.

Iskustvo iz tog plana koje prelazi u sadašnji prototip uključuje taman ram, ugašeno pozadinsko svjetlo u mirovanju, manju zonu prikaza i probu radara uz završnu letvicu. Rezervne stavke poput BH1750, rupe u ramu za taj senzor i kondenzatora na napajanju treba razmatrati tek ako stvarna proba pokaže potrebu.

[Carina Srbije](https://www.carina.rs/putnici/pitanja-i-odgovori/postanske-posiljke.html) · [UIO BiH](https://www.uino.gov.ba/portal/bs/informacije-gradjanima/kupovina-putem-interneta/) · [Guition iskustvo s treperenjem](https://forum.lvgl.io/t/esp32-8048s070-7inch-display-platformio-problem-with-flickering/22112) · [Radar iza ogledala](https://forum.magicmirror.builders/post/118163)
