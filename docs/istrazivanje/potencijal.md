# Potencijal (kratko, bez biznis plana)

Biznis se radi tek kad moje ogledalo radi stabilno. Ovdje samo bilješke šta treba imati na umu od početka, da se kasnije ne prepravlja.

## Šta čini ovo prodajnim

- **Izgled**: pravo pirolitičko staklo i čisto crn UI. Folija i sivi pravougaonik ubijaju utisak.
- **Podešavanje bez kabla**: kupac skenira QR, upiše Wi-Fi i grad sa telefona. Nema kompajliranja.
- **Radi bez Home Assistanta**, a uz HA dobija više (MQTT).
- **Custom po kupcu**: dimenzije stakla i okvira, logo, raspored, jezik. Sve kroz jedan JSON profil, isti firmware.
- **Dvije linije**: C kao jeftino kompaktno ogledalo (hodnik, kupatilo), B kao veliko premium.

## Odluke koje već sada štite prodaju

- Izvori podataka dozvoljavaju komercijalnu upotrebu ([ADR 0005](../odluke/0005-izvori-podataka.md)).
- OTA sa rollbackom prije prvog kupca.
- BSP izdvojen, da nestašica jedne ploče ne zaustavi proizvodnju.

## Šta ne obećavati kupcima

- Spotify: dev mode od 2/2026 traži Premium i max 5 korisnika po aplikaciji. Lični modul, ne prodajna funkcija.

## Otvorena pitanja za kasnije

- Kalendar preko OAuth-a (Google verifikacija aplikacije je spor proces)
- CE/EMC za prodaju u EU, garancija, sigurnost stakla (kaljeno)
- Cijena stakla i okvira po m², vrijeme izrade po komadu
