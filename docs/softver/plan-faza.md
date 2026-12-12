# Plan faza

| Faza | Šta | Gotovo kad |
|---|---|---|
| **0** | Struktura repoa, odluke, config šema (ovaj commit) | ADR-ovi 0002, 0003, 0005 prihvaćeni |
| **1** | ESP-IDF projekat, BSP, ekran + LVGL, crna pozadina, srpski font, sat (bez mreže, RTC iz builda) | sat radi na ploči iza stakla |
| **2** | Wi-Fi preko C6, SNTP, MET Norway prognoza, keš | prognoza se osvježava, preživi pad interneta |
| **3** | mmWave radar, BME280, gašenje ekrana, noćni režim (sat + zalazak sunca) | ekran se sam pali kad priđem |
| **4** | Config u JSON-u, web stranica sa telefona, kalendar (ICS), notifikacije (ntfy), Spotify now-playing, provisioning (SoftAP + QR) | sve se podešava bez kabla i bez rekompajliranja |
| **5** | OTA sa rollbackom, watchdog, 7 dana stabilnog rada (MQTT/HA tek za kupce) | ogledalo visi na zidu sedmicu bez intervencije |
| **6** | Opcija B: `platform-linux/` koristi istu šemu, iste MQTT teme i istu config stranicu | ista config datoteka radi na oba |
| v2 | gestovi (ako rade kroz staklo), glasovna kontrola (ESP-SR) | po želji |
| Biznis | kalkulacija, landing, profili kupaca | tek posle faze 5 |

Dok ploča ne stigne: faza 1 se može početi u LVGL simulatoru na laptopu (SDL), pa na ploču ide samo BSP.
