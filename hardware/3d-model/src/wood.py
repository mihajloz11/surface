"""Drveni dijelovi: ram od običnih letvi (radiš sam), poleđina, francuska letvica.

Ram je "sendvič" od 8 komada:
  lice   4 × ravna letva 20 × 50, gering 45°  (vidi se sprijeda)
  kutija 4 × kvadratna letva 40 × 40, gering 45° (iza lica, nosi staklo i poleđinu)
Lice prelazi 7 mm preko stakla, pa falc nastaje sam, bez stone testere.
Kutija je uvučena 2 mm od ivice lica (linija sjene) i preklapa geringe lica, pa ih
ojačava. Svi vijci idu sa zadnje strane i pokriva ih poleđina.
"""
import build123d as bd
from cad import model

from spec import *  # noqa: F401,F403

# rupe za ventilaciju kroz gornju i donju kutiju (vodoravno, iz spoljne strane u šupljinu)
VENT_D = 8.0
VENT_Z = -35.0
TOP_VENTS_X = (-100.0, -60.0, 60.0, 100.0)
BOTTOM_VENTS_X = (40.0, 80.0, 120.0)
DHT_Z = Z_FACE_BACK - BOX_D / 2            # -40, sredina kutije
DHT_VENT_D = 6.0
DHT_VENTS_X = (DHT_X - 9.0, DHT_X, DHT_X + 9.0)

# vijci 4 × 50 kutija -> lice (sa zadnje strane kutije, 10 mm ulaze u lice)
BOX_SCREW_D = 4.5
BOX_SCREW_CB = 9.0          # upuštenje za glavu
FACE_PILOT_D = 2.5
FACE_PILOT_L = 9.0


def box_face_screws():
    pts = [(sx * BOX_MID, y) for sx in (-1, 1) for y in (-330.0, -200.0, 0.0, 200.0, 330.0)]
    pts += [(x, BOX_MID_Y) for x in (-260.0, -150.0, 150.0, 260.0)]
    pts += [(x, -BOX_MID_Y) for x in (-200.0, -60.0, 60.0, 200.0)]
    return pts


def _mitre_prism(which, ox, oy, ix, iy, z0, depth):
    """Trapez jedne strane rama: spoljna ivica + unutrašnja ivica, dijagonale ugao-ugao."""
    pts = {
        "top": [(-ox, oy), (ox, oy), (ix, iy), (-ix, iy)],
        "bottom": [(-ox, -oy), (-ix, -iy), (ix, -iy), (ox, -oy)],
        "left": [(-ox, -oy), (-ox, oy), (-ix, iy), (-ix, -iy)],
        "right": [(ox, -oy), (ix, -iy), (ix, iy), (ox, oy)],
    }[which]
    face = bd.Polygon(*pts, align=None).face()
    if face.normal_at().Z < 0:
        face = bd.Polygon(*reversed(pts), align=None).face()
    return bd.Pos(0, 0, z0 - 1) * bd.extrude(face, depth + 2)


# --- lice (letva 20 × 50) ----------------------------------------------------------
def _face_blank():
    outer = bd.Pos(0, 0, -FACE_T / 2) * bd.Box(OUTER_W, OUTER_H, FACE_T)
    front = outer.edges().filter_by(bd.Axis.Z, reverse=True).group_by(bd.Axis.Z)[-1]
    outer = outer.fillet(FRONT_ROUND, front)
    blank = outer - bd.Pos(0, 0, -FACE_T / 2) * bd.Box(OPEN_W, OPEN_H, FACE_T + 2)
    rim = [e for e in blank.edges().filter_by(bd.GeomType.LINE)
           if abs(e.center().Z) < 1e-3 and (abs(abs(e.center().X) - OPEN_W / 2) < 1e-3
                                            or abs(abs(e.center().Y) - OPEN_H / 2) < 1e-3)]
    return blank.chamfer(OPEN_CHAMFER, None, rim)


def face_piece(which):
    p = _face_blank() & _mitre_prism(which, OUTER_W / 2, OUTER_H / 2, OPEN_W / 2, OPEN_H / 2,
                                     Z_FACE_BACK, FACE_T)
    if which == "top":
        # džep Ø30 dubok 15 sa zadnje strane: ispred radara ostaje 5 mm drveta
        p -= bd.Pos(RADAR_X, BOX_MID_Y, Z_FACE_BACK + RADAR_FACE_DEPTH / 2) * bd.Cylinder(
            RADAR_HOLE_D / 2, RADAR_FACE_DEPTH)
    # pilot rupe za vijke iz kutije (da se lice ne raspukne)
    for x, y in box_face_screws():
        if _in_sector(which, x, y):
            p -= bd.Pos(x, y, Z_FACE_BACK + FACE_PILOT_L / 2) * bd.Cylinder(FACE_PILOT_D / 2, FACE_PILOT_L)
    p.label = f"lice_{ {'top': 'gornje', 'bottom': 'donje', 'left': 'lijevo', 'right': 'desno'}[which] }"
    p.color = C_WOOD
    return p


def _in_sector(which, x, y):
    """Vijci leže na sredini kutije: gornji/donji na y = ±371, bočni na x = ±271."""
    return {"top": abs(y - BOX_MID_Y) < 1e-6, "bottom": abs(y + BOX_MID_Y) < 1e-6,
            "left": abs(x + BOX_MID) < 1e-6, "right": abs(x - BOX_MID) < 1e-6}[which]


# --- kutija (letva 40 × 40) --------------------------------------------------------
def _box_blank():
    outer = bd.Pos(0, 0, Z_FACE_BACK - BOX_D / 2) * bd.Box(BOX_OUT_W, BOX_OUT_H, BOX_D)
    return outer - bd.Pos(0, 0, Z_FACE_BACK - BOX_D / 2) * bd.Box(INNER_W, INNER_H, BOX_D + 2)


def box_piece(which):
    p = _box_blank() & _mitre_prism(which, BOX_OUT_W / 2, BOX_OUT_H / 2, INNER_W / 2, INNER_H / 2,
                                    Z_BACK, BOX_D)
    if which == "top":
        # rupa Ø30 kroz kutiju za nosač radara + kanal 8 × 6 na zadnjoj ivici za žice
        p -= bd.Pos(RADAR_X, BOX_MID_Y, Z_FACE_BACK - BOX_D / 2) * bd.Cylinder(RADAR_HOLE_D / 2, BOX_D + 2)
        g_len = BOX_MID_Y - INNER_H / 2 + 1
        p -= bd.Pos(RADAR_X, INNER_H / 2 - 1 + g_len / 2, Z_BACK + GROOVE_D / 2) * bd.Box(GROOVE_W, g_len, GROOVE_D)
        for x in TOP_VENTS_X:
            p -= bd.Pos(x, BOX_MID_Y, VENT_Z) * bd.Rot(90, 0, 0) * bd.Cylinder(VENT_D / 2, BOX_T + 4)
    if which == "bottom":
        for x in BOTTOM_VENTS_X:
            p -= bd.Pos(x, -BOX_MID_Y, VENT_Z) * bd.Rot(90, 0, 0) * bd.Cylinder(VENT_D / 2, BOX_T + 4)
        for x in DHT_VENTS_X:
            p -= bd.Pos(x, -BOX_MID_Y, DHT_Z) * bd.Rot(90, 0, 0) * bd.Cylinder(DHT_VENT_D / 2, BOX_T + 4)
    for x, y in box_face_screws():
        if _in_sector(which, x, y):
            p -= bd.Pos(x, y, Z_FACE_BACK - BOX_D / 2) * bd.Cylinder(BOX_SCREW_D / 2, BOX_D + 2)
            p -= bd.Pos(x, y, Z_BACK + 1.5) * bd.Cylinder(BOX_SCREW_CB / 2, 3.0)
    p.label = f"kutija_{ {'top': 'gornja', 'bottom': 'donja', 'left': 'lijeva', 'right': 'desna'}[which] }"
    p.color = C_WOOD
    return p


@model
def lice_gornje():
    return face_piece("top")


@model
def lice_donje():
    return face_piece("bottom")


@model
def lice_lijevo():
    return face_piece("left")


@model
def lice_desno():
    return face_piece("right")


@model
def kutija_gornja():
    return box_piece("top")


@model
def kutija_donja():
    return box_piece("bottom")


@model
def kutija_lijeva():
    return box_piece("left")


@model
def kutija_desna():
    return box_piece("right")


# --- poleđina ----------------------------------------------------------------------
GROMMET_X = 150.0
GROMMET_Y = 95.0
# vijci francuske letvice (kroz letvicu i poleđinu u gornju kutiju)
CLEAT_SCREWS_X = (-180.0, -80.0, 80.0, 180.0)


def back_screw_points():
    """Vijci 3 × 20 poleđina -> zadnja ivica kutije. Nijedan nije na radaru (x = 0 gore),
    ispod letvice ni ispod odstojnika."""
    pts = [(sx * BOX_MID, y) for sx in (-1, 1) for y in (-300.0, -100.0, 100.0, 300.0)]
    pts += [(x, BOX_MID_Y) for x in (-240.0, 240.0)]
    pts += [(x, -BOX_MID_Y) for x in (-265.0, -130.0, 0.0, 130.0, 265.0)]
    return pts


def hatch_bolt_points():
    ox = HATCH_W / 2 + HATCH_OVERLAP / 2
    oy = HATCH_H / 2 + HATCH_OVERLAP / 2
    return [(SCREEN_CX + sx * ox, SCREEN_CY + sy * oy) for sx in (-1, 1) for sy in (-1, 1)]


@model
def poledjina():
    p = bd.Pos(0, 0, Z_BACK - BACK_T / 2) * bd.Box(BACK_W, BACK_H, BACK_T)
    p -= bd.Pos(SCREEN_CX, SCREEN_CY, Z_BACK - BACK_T / 2) * bd.Box(HATCH_W, HATCH_H, BACK_T + 2)
    p -= bd.Pos(GROMMET_X, GROMMET_Y, Z_BACK - BACK_T / 2) * bd.Cylinder(GROMMET_HOLE / 2, BACK_T + 2)
    for x, y in back_screw_points():
        p -= bd.Pos(x, y, Z_BACK - BACK_T / 2) * bd.Cylinder(1.75, BACK_T + 2)
    for x, y in hatch_bolt_points():
        p -= bd.Pos(x, y, Z_BACK - BACK_T / 2) * bd.Cylinder(M3_CLEAR / 2, BACK_T + 2)
    p.label = "poledjina"
    p.color = C_HDF
    return p


@model
def poledjina_2d():
    """Kontura poleđine za CNC/laser (DXF), pogled sa unutrašnje strane = sa strane rama."""
    f = bd.Rectangle(BACK_W, BACK_H).face()
    f -= bd.Pos(SCREEN_CX, SCREEN_CY) * bd.Rectangle(HATCH_W, HATCH_H).face()
    f -= bd.Pos(GROMMET_X, GROMMET_Y) * bd.Circle(GROMMET_HOLE / 2).face()
    for x, y in back_screw_points():
        f -= bd.Pos(x, y) * bd.Circle(1.75).face()
    for x, y in hatch_bolt_points():
        f -= bd.Pos(x, y) * bd.Circle(M3_CLEAR / 2).face()
    f.label = "poledjina_2d"
    return f


# --- francuska letvica (par) ---------------------------------------------------------
Z_PANEL_BACK = Z_BACK - BACK_T          # -64
Z_WALL = Z_PANEL_BACK - CLEAT_T         # -82
CLEAT_TOP = BACK_H / 2                  # 388
CLEAT_MIRROR_BOTTOM = CLEAT_TOP - CLEAT_H + CLEAT_T   # na strani ogledala
CLEAT_WALL_LOW = CLEAT_MIRROR_BOTTOM - CLEAT_T        # vrh kosine na strani zida


def _cleat_from_yz(pts, label):
    face = bd.Plane.YZ * bd.Polygon(*pts, align=None).face()
    if face.normal_at().X < 0:
        face = bd.Plane.YZ * bd.Polygon(*reversed(pts), align=None).face()
    s = bd.Pos(-CLEAT_L / 2, 0, 0) * bd.extrude(face, CLEAT_L)
    s.label = label
    s.color = "#b08a5a"
    return s


@model
def letvica_ogledalo():
    pts = [(CLEAT_WALL_LOW, Z_WALL), (CLEAT_TOP, Z_WALL), (CLEAT_TOP, Z_PANEL_BACK),
           (CLEAT_MIRROR_BOTTOM, Z_PANEL_BACK)]
    s = _cleat_from_yz(pts, "letvica_ogledalo")
    y = (CLEAT_TOP + CLEAT_MIRROR_BOTTOM) / 2 + 4.0
    for x in CLEAT_SCREWS_X:
        s -= bd.Pos(x, y, (Z_WALL + Z_PANEL_BACK) / 2) * bd.Cylinder(2.25, CLEAT_T + 2)
        s -= bd.Pos(x, y, Z_WALL + 2.0) * bd.Cylinder(4.5, 4.0)
    s.label = "letvica_ogledalo"
    return s


@model
def letvica_zid():
    bottom = CLEAT_WALL_LOW - CLEAT_H + CLEAT_T
    pts = [(bottom, Z_WALL), (CLEAT_WALL_LOW, Z_WALL), (CLEAT_MIRROR_BOTTOM, Z_PANEL_BACK),
           (bottom, Z_PANEL_BACK)]
    return _cleat_from_yz(pts, "letvica_zid")


if __name__ == "__main__":
    for fn in (lice_gornje, lice_donje, lice_lijevo, lice_desno,
               kutija_gornja, kutija_donja, kutija_lijeva, kutija_desna,
               poledjina, letvica_ogledalo, letvica_zid):
        fn()
