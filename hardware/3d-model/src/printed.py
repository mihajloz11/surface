"""3D-print dijelovi. Svaki je modelovan u položaju za štampu (Z = smjer slojeva).

Materijal: PETG (crni). PLA samo ako ogledalo nije na suncu/kod radijatora.
Check: cad model dfm "$ID" --process printing --technology fdm --material petg
"""
import build123d as bd
from cad import model

from spec import *  # noqa: F401,F403

PRINT_COLOR = C_PRINT


def _mat(part, label, color=PRINT_COLOR):
    part.label = label
    part.color = color
    return part


def _box(w, h, t, x=0.0, y=0.0, z=0.0):
    """Kutija centrirana u XY, od z do z+t."""
    return bd.Pos(x, y, z + t / 2) * bd.Box(w, h, t)


def _cyl(r, t, x=0.0, y=0.0, z=0.0):
    return bd.Pos(x, y, z + t / 2) * bd.Cylinder(r, t)


def _hex_prism(af, t, x=0.0, y=0.0, z=0.0):
    r = af / 3 ** 0.5  # poluprečnik opisane kružnice
    return bd.Pos(x, y, z) * bd.extrude(bd.RegularPolygon(r, 6, major_radius=True).face(), t)


# ---------------------------------------------------------------------------
# 1. Nosač ekrana: lijepi se 3M VHB trakom na zadnju stranu stakla.
#    Štampa: prednja strana (prirubnica) na podlozi. Crni PETG.
# ---------------------------------------------------------------------------
WIN_W = ACTIVE_W + 2.0
WIN_H = ACTIVE_H + 2.0
BOSS_PTS = [(sx * CR_BOSS_X, sy * CR_BOSS_Y) for sx in (-1, 1) for sy in (-1, 1)]


@model
def nosac_ekrana():
    body = _box(CR_FL_W, CR_FL_H, CR_FLANGE_T)
    body += _box(CR_OUT_W, CR_OUT_H, CR_WALL_H)
    for x, y in BOSS_PTS:
        body += _cyl(CR_BOSS_D / 2, CR_BOSS_H, x, y)
        # rebro od stuba do zida (ukrućenje)
        sx = 1 if x > 0 else -1
        body += _box(CR_BOSS_X - CR_OUT_W / 2 + 1, 3.0, CR_BOSS_H - 1.0,
                     sx * (CR_OUT_W / 2 + (CR_BOSS_X - CR_OUT_W / 2) / 2 - 0.5), y)
    # ležište LCD-a (iznad crnog ruba)
    body -= _box(CR_POCKET_W, CR_POCKET_H, CR_WALL_H + 1, z=CR_LEDGE)
    # prozor za aktivnu zonu
    body -= _box(WIN_W, WIN_H, CR_LEDGE + 2, ACTIVE_DX, ACTIVE_DY, -1)
    # rupe za M3 heat-set insert odozgo
    for x, y in BOSS_PTS:
        body -= _cyl(INSERT_M3_D / 2, INSERT_M3_L + 0.01, x, y, CR_BOSS_H - INSERT_M3_L)
        body -= _cyl(M3_CLEAR / 2 - 0.2, 4.0, x, y, CR_BOSS_H - INSERT_M3_L - 4.0)
    # prorezi za vađenje LCD-a odvijačem (gornja i donja strana) + za FPC/kablove
    for sy in (-1, 1):
        body -= _box(20.0, CR_WALL + 2, CR_WALL_H, 0, sy * (CR_POCKET_H / 2 + CR_WALL / 2), CR_LEDGE + 2.0)
    for sx in (-1, 1):
        body -= _box(CR_WALL + 2, 30.0, CR_WALL_H, sx * (CR_POCKET_W / 2 + CR_WALL / 2), 0, CR_LEDGE + 2.0)
    # uvodna kosina na ulazu ležišta: LCD sam upadne i centrira se
    mouth = [e for e in body.edges().filter_by(bd.GeomType.LINE)
             if abs(e.center().Z - CR_WALL_H) < 1e-3 and e.length > 5
             and (abs(abs(e.center().X) - CR_POCKET_W / 2) < 1e-3 or abs(abs(e.center().Y) - CR_POCKET_H / 2) < 1e-3)]
    body = body.chamfer(0.8, None, mouth)
    return _mat(body, "nosac_ekrana")


# ---------------------------------------------------------------------------
# 2. Stezaljka ekrana (2 kom): poprečna T-gredica, pritiska PCB preko EVA pjene.
#    Štampa: ravna strana na podlozi, rebro gore.
# ---------------------------------------------------------------------------
CL_LEN = 2 * CR_BOSS_X + 12.0


@model
def stezaljka_ekrana():
    bar = _box(CL_LEN, CL_W, CL_T)
    bar += _box(2 * CR_BOSS_X - 16.0, 2.4, 5.0, z=CL_T)
    for sx in (-1, 1):
        bar -= _cyl(M3_CLEAR / 2, CL_T + 2, sx * CR_BOSS_X, 0, -1)
        # prorezi za vezicu: kablovi senzora i USB-C se vežu za stezaljku (rasterećenje)
        for sy in (-1, 1):
            bar -= _box(4.0, 2.0, CL_T + 2, sx * 45.0, sy * 4.6, -1)
    return _mat(bar, "stezaljka_ekrana")


# ---------------------------------------------------------------------------
# 3. Držač stakla (8 kom). Naslanja se na zid falca, stopa pritiska staklo
#    preko gumene/filc podloške. Vijak 3,5×30 ide vodoravno u drvo; prorez
#    dozvoljava da se blok spusti na staklo pa zategne.
#    Lokalno: z=0 strana uz drvo (na podlozi), y=0 stopa ka staklu.
# ---------------------------------------------------------------------------
GC_SLOT = 5.0


@model
def drzac_stakla():
    blk = bd.Pos(0, GC_H / 2, GC_REACH / 2) * bd.Box(GC_LEN, GC_H, GC_REACH)
    slot_y = GC_H / 2 + 1.0
    slot = bd.Pos(0, slot_y, -1) * bd.extrude(
        bd.SlotCenterToCenter(GC_SLOT, WOOD_SCREW_D + 0.3, rotation=90).face(), GC_REACH + 2)
    head = bd.Pos(0, slot_y, GC_REACH - 3.5) * bd.extrude(
        bd.SlotCenterToCenter(GC_SLOT, WOOD_SCREW_HEAD + 0.6, rotation=90).face(), 4.0)
    blk = blk - slot - head
    # kosina na vanjskoj gornjoj ivici (manje plastike, bez oštrih ivica)
    edges = blk.edges().filter_by(bd.Axis.X).group_by(bd.Axis.Y)[-1].sort_by(bd.Axis.Z)[-1:]
    blk = blk.chamfer(2.5, None, edges)
    return _mat(blk, "drzac_stakla")


# ---------------------------------------------------------------------------
# 4. Nosač radara HMMD: okrugla cijev Ø34 u rupi Ø35 (kroz kutiju + 15 mm u lice).
#    Ploča radara leži na stepeniku RADAR_AIR (6,2 mm) ispod vrha, pa je ispred
#    antene vazduh pa 5 mm drveta (Waveshare Radome Design Guide). Vrh cijevi se
#    naslanja na dno rupe u licu. Žice izlaze kroz prorez na dnu ka kanalu.
#    Štampa: kraj sa prorezom dole, ploča se ubacuje odozgo.
# ---------------------------------------------------------------------------
RH_D = RADAR_HOLE_D - 2 * FIT_WOOD          # 34
RH_LEN = RADAR_POCKET_DEPTH                  # 55
RH_SEAT = RADAR_T + 0.2
RH_SEAT_Z = RH_LEN - RADAR_AIR - RH_SEAT     # dno sjedišta ploče
RH_BOARD = RADAR_W + 2 * FIT_SLIDE           # 20,5


@model
def nosac_radara():
    t = _cyl(RH_D / 2, RH_LEN)
    # uvodna kosina na kraju koji prvi ulazi u rupu
    t = t.chamfer(LEAD_IN, None, t.edges().group_by(bd.Axis.Z)[-1])
    # prolaz za ploču odozgo + vazduh ispred antene
    t -= _box(RH_BOARD, RH_BOARD, RH_LEN - RH_SEAT_Z + 0.01, z=RH_SEAT_Z)
    # kroz cijev ispod ploče (komponente, igle, žice)
    t -= _box(RADAR_W - 2.0, RADAR_H - 2.0, RH_LEN + 2, z=-1)
    # ureži za J2 konektor/dupont iza ploče (strana +Y)
    t -= _box(15.0, 4.5, RH_SEAT_Z + 0.5, 0, RADAR_H / 2 - 2.25, -0.01)
    # prorez za žice ka kanalu u kutiji (strana -Y, kraj uz poleđinu)
    t -= _box(GROOVE_W, RH_D / 2, GROOVE_D + 2, 0, -RH_D / 4 - 1, -1)
    # 2 ispupčenja 0,5 mm iznad ploče: ploča uskoči i ne pada ka drvetu
    for sx in (-1, 1):
        t += _box(0.5, 8.0, 0.8, sx * (RH_BOARD / 2 - 0.25), 0, RH_SEAT_Z + RH_SEAT)
    return _mat(t, "nosac_radara")


# ---------------------------------------------------------------------------
# 5. Nosač DHT11: kutija otvorena ka zidu falca donje letve, preko 3 rupe Ø6
#    koje vode zrak iz sobe. Senzor gleda u rupe. 2 vijka 3,5×25 u drvo.
#    Lokalno: z=0 zadnja (zatvorena) strana na podlozi, z=DH_T strana uz drvo.
# ---------------------------------------------------------------------------
DH_IN_L = DHT_PCB_W + 3.0 + 14.0     # PCB + dupont
DH_IN_W = 16.0
DH_WALL = 2.0
DH_T = DHT_BODY_T + 1.6 + 1.0 + 4.0  # tijelo + PCB + zazor + prostor za lemove
DH_EAR = 10.0


@model
def nosac_dht11():
    out_l = DH_IN_L + 2 * DH_WALL
    out_w = DH_IN_W + 2 * DH_WALL
    b = _box(out_l, out_w, DH_T)
    b += _box(out_l + 2 * DH_EAR, out_w, DH_T)
    b -= _box(DH_IN_L, DH_IN_W, DH_T, z=DH_WALL)
    # stepenik na koji legne PCB (senzor ka drvu)
    pcb_top = DH_T - DHT_BODY_T - 1.0
    shelf_top = pcb_top - 1.6
    shelf = _box(DH_IN_L, DH_IN_W, shelf_top - DH_WALL + 0.01, z=DH_WALL - 0.01)
    shelf -= _box(DH_IN_L - 6.0, DH_IN_W - 4.0, DH_T, z=DH_WALL)
    b += shelf
    # rupa za žice kroz zadnju stranu, na kraju sa iglama (-X)
    b -= _cyl(3.5, DH_WALL + 2, -(DH_IN_L / 2 - 6.0), 0, -1)
    for sx in (-1, 1):
        b -= _cyl(WOOD_SCREW_D / 2 + 0.2, DH_T + 2, sx * (out_l / 2 + DH_EAR / 2), 0, -1)
    return _mat(b, "nosac_dht11")


# ---------------------------------------------------------------------------
# 6/7. Servisni otvor: okvir iznutra (matice M3 u ležištima) + poklopac spolja.
# ---------------------------------------------------------------------------
HR_OUT_W = HATCH_W + 2 * HATCH_OVERLAP
HR_OUT_H = HATCH_H + 2 * HATCH_OVERLAP
HR_T = 4.0
HR_BOLTS = [(sx * (HATCH_W / 2 + HATCH_OVERLAP / 2), sy * (HATCH_H / 2 + HATCH_OVERLAP / 2))
            for sx in (-1, 1) for sy in (-1, 1)]


@model
def okvir_otvora():
    r = _box(HR_OUT_W, HR_OUT_H, HR_T) - _box(HATCH_W, HATCH_H, HR_T + 2, z=-1)
    for x, y in HR_BOLTS:
        r -= _cyl(M3_CLEAR / 2, HR_T + 2, x, y, -1)
        r -= _hex_prism(M3_NUT_AF, M3_NUT_T + 0.01, x, y, HR_T - M3_NUT_T)
    return _mat(r, "okvir_otvora")


@model
def poklopac_otvora():
    c = _box(HR_OUT_W, HR_OUT_H, HATCH_T)
    for x, y in HR_BOLTS:
        c -= _cyl(M3_CLEAR / 2, HATCH_T + 2, x, y, -1)
    # ventilacioni prorezi iznad ploče
    for i in range(-6, 7):
        c -= bd.Pos(i * 14.0, 0, -1) * bd.extrude(
            bd.SlotCenterToCenter(40.0, 5.0, rotation=90).face(), HATCH_T + 2)
    # vidljiva strana (gore pri štampi = ka zidu, spolja na poleđini): oborene ivice
    rim = c.edges().filter_by(bd.GeomType.LINE).group_by(bd.Axis.Z)[-1]
    rim = [e for e in rim if abs(abs(e.center().X) - HR_OUT_W / 2) < 1e-3 or abs(abs(e.center().Y) - HR_OUT_H / 2) < 1e-3]
    c = c.chamfer(EDGE, None, rim)
    return _mat(c, "poklopac_otvora")


# ---------------------------------------------------------------------------
# 8. Uvodnica USB-C kabla sa rasterećenjem (vezica kroz jezičak).
#    Štampa: prirubnica na podlozi.
# ---------------------------------------------------------------------------
@model
def uvodnica_usb():
    g = _cyl(12.0, 2.0)
    g += _cyl(GROMMET_HOLE / 2 - FIT_WOOD / 2, 2.0 + BACK_T - 0.6, z=0)
    g += bd.Pos(0, 0, 2.0 + BACK_T - 0.6) * bd.Cone(GROMMET_HOLE / 2 - FIT_WOOD / 2,
                                                    GROMMET_HOLE / 2 - FIT_WOOD / 2 - 0.6, 0.6, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    g += _box(10.0, 26.0, 2.0, 0, 13.0 + GROMMET_HOLE / 2 - 4.0, 0)
    g -= _cyl(USB_CABLE_D / 2 + 0.6, 20, z=-1)
    # prorez da se kabl ubaci sa strane (kabl ostaje uključen)
    g -= _box(USB_CABLE_D * 0.8, 14.0, 20, 0, -7.0, -1)
    for y in (12.0, 20.0):
        g -= _box(4.5, 2.2, 10, 0, y + GROMMET_HOLE / 2 - 4.0, -1)
    return _mat(g, "uvodnica_usb")


# ---------------------------------------------------------------------------
# 9. Donji odstojnik od zida (2 kom), debljine kao francuska letvica.
# ---------------------------------------------------------------------------
@model
def odstojnik_zid():
    o = _box(40.0, 40.0, BUMPER_T)
    o -= _cyl(2.2, BUMPER_T + 2, z=-1)
    o -= _cyl(4.2, 4.0, z=BUMPER_T - 4.0)  # upušteno za glavu 4×35
    return _mat(o, "odstojnik_zid")


# ---------------------------------------------------------------------------
# 10. Kopča za kablove (8 kom), lijepi se 3M trakom na drvo/poleđinu.
# ---------------------------------------------------------------------------
@model
def kopca_kabla():
    k = _box(20.0, 12.0, 1.6)
    k += _box(10.0, 12.0, 7.0, z=1.6)
    k -= bd.Pos(0, 0, 4.4) * bd.Rot(90, 0, 0) * bd.Cylinder(2.6, 14)
    k -= _box(3.0, 14.0, 4.0, z=5.4)
    return _mat(k, "kopca_kabla")


# ---------------------------------------------------------------------------
# 12. Ugaonik kutije (4 kom): L iznutra u svaki ugao kutije, iza stakla.
#     Drži gering kutije pod 90° dok se ljepilo suši i kasnije nosi težinu.
#     2 vijka 3,5 × 16 po kraku u kutiju. Štampa: ravno, kraci na podlozi.
# ---------------------------------------------------------------------------
@model
def ugaonik_kutije():
    leg_a = _box(CB_LEG, CB_T, CB_H, CB_LEG / 2, CB_T / 2)
    leg_b = _box(CB_T, CB_LEG, CB_H, CB_T / 2, CB_LEG / 2)
    gusset = bd.extrude(bd.Polygon((CB_T, CB_T), (CB_T + 18, CB_T), (CB_T, CB_T + 18), align=None).face(), CB_H)
    u = leg_a + leg_b + gusset
    for d in (35.0, 60.0):
        # rupe kroz krak, upuštene sa unutrašnje strane
        u -= bd.Pos(d, CB_T / 2, CB_H / 2) * bd.Rot(90, 0, 0) * bd.Cylinder(WOOD_SCREW_D / 2 + 0.2, CB_T + 2)
        u -= bd.Pos(d, CB_T - 0.95, CB_H / 2) * bd.Rot(90, 0, 0) * bd.Cone(3.6, 1.95, 1.9)
        u -= bd.Pos(CB_T / 2, d, CB_H / 2) * bd.Rot(0, 90, 0) * bd.Cylinder(WOOD_SCREW_D / 2 + 0.2, CB_T + 2)
        u -= bd.Pos(CB_T - 0.95, d, CB_H / 2) * bd.Rot(0, -90, 0) * bd.Cone(3.6, 1.95, 1.9)
    return _mat(u, "ugaonik_kutije")


# ---------------------------------------------------------------------------
# 11. Podmetač stakla (2 kom): staklo stoji na njima u donjem falcu.
# ---------------------------------------------------------------------------
@model
def podmetac_stakla():
    p = _box(40.0, GLASS_T, GLASS_GAP)
    return _mat(p, "podmetac_stakla")


if __name__ == "__main__":
    nosac_ekrana()
    stezaljka_ekrana()
    drzac_stakla()
    nosac_radara()
    nosac_dht11()
    okvir_otvora()
    poklopac_otvora()
    uvodnica_usb()
    odstojnik_zid()
    kopca_kabla()
    podmetac_stakla()
    ugaonik_kutije()
