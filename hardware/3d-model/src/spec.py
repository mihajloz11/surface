"""Surface: sve mjere na jednom mjestu (mm).

Koordinate sklopa: X desno, Y gore (ravan zida), Z ka sobi.
Ishodište = centar stakla u XY, prednja strana rama z = 0.
Vrijednosti označene MJERI su pretpostavke dok se ne izmjeri pravi komad.
"""

# --- staklo (Stopsol sivi 4 mm ili MirroView 4/6 mm) --------------------------
GLASS_W = 500.0
GLASS_H = 700.0
GLASS_T = 4.0            # 6.0 za MirroView 6 mm: sve ostalo se samo pomjeri

# --- drveni ram: "sendvič" od dvije obične letve, bez falca -------------------
# Lice: ravna letva 20 × 50 (vidi se sprijeda), 4 kom, gering 45°.
# Kutija: kvadratna letva 40 × 40 iza lica, 4 kom, gering 45°, lijepi se i šarafi
# na lice sa zadnje strane. Lice prelazi preko kutije ka unutra pa sam od sebe
# nastaje "falc" za staklo. Nijedan vijak se ne vidi sprijeda ni sa strane.
FACE_T = 20.0            # debljina lica (letva 20 × 50)
FACE_W = 50.0            # širina lica gledano sprijeda
BOX_T = 40.0             # širina kutije (letva 40 × 40)
BOX_D = 40.0             # dubina kutije
REVEAL = 2.0             # kutija uvučena 2 mm od ivice lica: namjerna linija sjene
GLASS_GAP = 1.0          # zazor stakla do kutije po strani
FELT = 1.0               # filc/crna traka između stakla i lica

INNER_W = GLASS_W + 2 * GLASS_GAP          # 502, unutrašnja strana kutije
INNER_H = GLASS_H + 2 * GLASS_GAP          # 702
BOX_OUT_W = INNER_W + 2 * BOX_T            # 582
BOX_OUT_H = INNER_H + 2 * BOX_T            # 782
OUTER_W = BOX_OUT_W + 2 * REVEAL           # 586, lice spolja = ukupna širina
OUTER_H = BOX_OUT_H + 2 * REVEAL           # 786
OPEN_W = OUTER_W - 2 * FACE_W              # 486, vidljivo ogledalo
OPEN_H = OUTER_H - 2 * FACE_W              # 686
OVERLAP = (GLASS_W - OPEN_W) / 2           # 7, lice prelazi preko stakla
FRAME_DEPTH = FACE_T + BOX_D               # 60
BOX_MID = INNER_W / 2 + BOX_T / 2          # 271, sredina bočne kutije (X)
BOX_MID_Y = INNER_H / 2 + BOX_T / 2        # 371, sredina gornje/donje kutije (Y)

Z_FRONT = 0.0
Z_FACE_BACK = -FACE_T                      # -20
Z_GLASS_FRONT = Z_FACE_BACK - FELT         # -21
Z_GLASS_BACK = Z_GLASS_FRONT - GLASS_T     # -25
Z_BACK = -FRAME_DEPTH                      # -60, zadnja ravan kutije

# --- poleđina: HDF/šperploča 4 mm, crno iznutra ------------------------------
BACK_T = 4.0
BACK_MARGIN = 3.0        # od spoljne ivice kutije
BACK_W = BOX_OUT_W - 2 * BACK_MARGIN       # 576
BACK_H = BOX_OUT_H - 2 * BACK_MARGIN       # 776

# --- ekran: Waveshare ESP32-S3-LCD-7 bez touch-a, SKU 30406 -------------------
LCD_W = 164.0            # obris ploče (Waveshare: ~164 × 97)
LCD_H = 97.0
LCD_T = 5.5              # MJERI: debljina LCD panela sa pozadinskim svjetlom
STACK_T = 13.0           # MJERI: od lica LCD-a do najviše komponente na PCB-u
ACTIVE_W = 154.2         # aktivna zona 7" 800×480 (MJERI pomak u odnosu na obris)
ACTIVE_H = 86.0
ACTIVE_DX = 0.0
ACTIVE_DY = 0.0

# položaj ekrana u ogledalu: centriran po X, gornji dio
SCREEN_CX = 0.0
SCREEN_CY = 215.0        # centar ekrana iznad centra stakla

# --- zazori za 3D print (po strani) ------------------------------------------
# Štampani dio ispadne ~0,1-0,2 mm veći spolja i manji u rupama, a stolar radi na ±0,5 mm.
FIT_WOOD = 0.5           # štampani dio u drveni džep/rupu
FIT_SLIDE = 0.25         # štampani dio u štampani dio ili ploča u ležište
LEAD_IN = 1.0            # kosina na ivici koja prva ulazi (lakše upadne)
EDGE = 0.8               # kosina na vidljivim spoljnim ivicama štampanih dijelova

# --- izgled rama ---------------------------------------------------------------
FRONT_ROUND = 2.0        # zaobljenje spoljne prednje ivice lica (brusni papir ili glodalo R2)
OPEN_CHAMFER = 1.0       # oborena ivica oko ogledala (brusni blok)

# --- nosač ekrana (3D print), lijepi se VHB trakom na staklo -----------------
VHB_T = 1.1              # 3M VHB 5952 / 4910 ~1,1 mm
FIT = 0.8                # zazor LCD-a u ležištu, ukupno (0,4 po strani: PETG + tolerancija ploče)
CR_WALL = 2.4
CR_LEDGE = 0.8           # crni rub ispred LCD-a (4 sloja na 0,2)
CR_LEDGE_W = 3.0         # koliko rub ulazi preko ivice LCD-a
CR_FLANGE = 9.0          # prirubnica za VHB oko ležišta
CR_FLANGE_T = 2.0
CR_POCKET_W = LCD_W + FIT
CR_POCKET_H = LCD_H + FIT
CR_OUT_W = CR_POCKET_W + 2 * CR_WALL
CR_OUT_H = CR_POCKET_H + 2 * CR_WALL
CR_FL_W = CR_OUT_W + 2 * CR_FLANGE
CR_FL_H = CR_OUT_H + 2 * CR_FLANGE
CR_WALL_H = CR_LEDGE + LCD_T + 0.5         # zidovi drže samo LCD, PCB slobodan za konektore
FOAM_T = 3.0             # EVA pjena između PCB-a i stezaljke (sabije se ~1 mm)
CR_BOSS_D = 10.0
CR_BOSS_H = CR_LEDGE + STACK_T + FOAM_T - 1.0   # vrh stuba = naslon stezaljke
CR_BOSS_X = CR_OUT_W / 2 + 4.0
CR_BOSS_Y = 30.0
INSERT_M3_D = 4.0        # rupa za M3 heat-set insert (Ruthex M3×5,7: 4,0 mm)
INSERT_M3_L = 6.0
M3_CLEAR = 3.4
M3_HEAD_D = 6.0
M3_NUT_AF = 5.7          # M3 matica 5,5 + zazor
M3_NUT_T = 2.6

# --- stezaljka ekrana (2 kom) ----------------------------------------------
CL_W = 14.0
CL_T = 4.0

# --- držači stakla (8 kom) --------------------------------------------------
GC_LEN = 30.0            # duž ivice
GC_REACH = 14.0          # koliko ulazi preko stakla (od zida falca)
GC_H = 22.0              # visina bloka (Z)
GC_PAD = 1.5             # gumena/filc podloška ispod stope
WOOD_SCREW_D = 3.5       # 3,5 × 30 iverica/drvo
WOOD_SCREW_HEAD = 7.0

# --- radar: Waveshare HMMD (S3KM1110), 20 × 20 mm --------------------------
RADAR_W = 20.0
RADAR_H = 20.0
RADAR_T = 1.6
RADAR_PARTS = 3.5        # MJERI: komponente + igle sa zadnje strane
RADAR_X = 0.0            # gornja strana rama, sredina (pinovi gore)
RADAR_FRONT_WOOD = 5.0   # drvo lica ispred antene (suvo drvo, bez metala, bez metalik boje)
RADAR_AIR = 6.2          # Waveshare HMMD Radome Design Guide: ~6,2 mm vazduha antena-kućište (±1,2)
RADAR_HOLE_D = 35.0      # okrugla rupa: burgija za šarke (Forstner) Ø35, ima je svaka gvožđara
RADAR_FACE_DEPTH = FACE_T - RADAR_FRONT_WOOD          # 15 mm u lice, sa zadnje strane
RADAR_POCKET_DEPTH = BOX_D + RADAR_FACE_DEPTH         # 55 ukupno (kroz kutiju + u lice)

# --- DHT11 modul (plava pločica 28 × 12, senzor 15,5 × 12 × 5,5) --------------
DHT_PCB_W = 28.0         # MJERI
DHT_PCB_H = 12.5
DHT_BODY_W = 15.5
DHT_BODY_H = 12.0
DHT_BODY_T = 5.5
DHT_X = -90.0            # donja kutija, lijevo od sredine, daleko od toplote ekrana
DHT_POCKET_W = 34.0
DHT_POCKET_H = 20.0
DHT_POCKET_DEPTH = 30.0
DHT_VENT_D = 5.0         # 4 rupe odozdo u džep

# --- kablovski kanali u letvama (sa zadnje strane) --------------------------
GROOVE_W = 8.0
GROOVE_D = 6.0

# --- servisni otvor na poleđini ---------------------------------------------
HATCH_W = 194.0          # ploča 164 × 97 izlazi kroz otvor (15 mm sa svake strane)
HATCH_H = 116.0          # gornja ivica poklopca 4 mm ispod zidne letvice
HATCH_OVERLAP = 11.0     # okvir i poklopac 216 × 146: staju na podlogu 220 × 220
HATCH_T = 3.0

# --- kačenje: francuska letvica (šperploča 18 mm, 45°) -----------------------
CLEAT_T = 18.0
CLEAT_H = 60.0
CLEAT_L = 420.0
# ugaonici kutije (3D print, 4 kom): drže gering kutije pod 90° iznutra
CB_LEG = 70.0
CB_T = 5.0
CB_H = 28.0
BUMPER_T = CLEAT_T       # donji odstojnici od zida iste debljine kao letvica

# --- USB-C uvodnica ----------------------------------------------------------
GROMMET_HOLE = 14.0      # rupa u poleđini
USB_CABLE_D = 4.0        # MJERI svoj kabl

# boje
C_WOOD = "#8a5a35"
C_GLASS = "#9fb3bf"
C_PRINT = "#202020"
C_PRINT_ALT = "#3a3a3a"
C_PCB = "#1f5d2e"
C_LCD = "#111418"
C_HDF = "#4a3f36"
