# 0004: mmWave LD2410C za prisustvo

**Status:** prihvaćeno

PIR ne radi kroz staklo. LD2410C (UART, 256000 baud po defaultu) vidi kroz staklo i razlikuje kretanje od mirnog prisustva, pa se ekran ne gasi dok stojiš ispred ogledala.

Logika: prisustvo → backlight on (PWM GPIO31), nema nikoga N minuta (default 2) → off. Noću tihi sati: ekran ostaje ugašen ili na minimalnoj svjetlini.

Rizik: debeo premaz može oslabiti signal. Testirati iza stvarnog stakla prije montaže.
