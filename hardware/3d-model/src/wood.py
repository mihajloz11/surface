"""Drveni dijelovi (radi stolar): 4 letve rama, poleđina, francuska letvica."""
import build123d as bd
from cad import model

from spec import *  # noqa: F401,F403

HX, HY = OUTER_W / 2, OUTER_H / 2
IX, IY = INNER_W / 2, INNER_H / 2
OX, OY = OPEN_W / 2, OPEN_H / 2
WOOD_MID = IY + WOOD / 2            # sredina punog drveta letve (Y za gornju/donju)
WOOD_MID_X = IX + WOOD / 2

# rupe za ventilaciju kroz gornju i donju letvu (odozgo/odozdo u šupljinu)
VENT_D = 8.0
VENT_Z = -28.0
TOP_VENTS_X = (-100.0, -60.0, 60.0, 100.0)
BOTTOM_VENTS_X = (40.0, 80.0, 120.0)
DHT_VENT_D = 6.0
DHT_VENTS_X = (DHT_X - 9.0, DHT_X, DHT_X + 9.0)
DHT_X_ = DHT_X


def _frame_blank():
    outer = bd.Pos(0, 0, -FRAME_DEPTH / 2) * bd.Box(OUTER_W, OUTER_H, FRAME_DEPTH)
    # spoljna prednja ivica zaobljena (R3), uglovi rama vertikalno ostaju oštri (spoj 45°)
    front = outer.edges().filter_by(bd.Axis.Z, reverse=True).group_by(bd.Axis.Z)[-1]
    outer = outer.fillet(FRONT_ROUND, front)
    opening = bd.Pos(0, 0, -FRAME_DEPTH / 2) * bd.Box(OPEN_W, OPEN_H, FRAME_DEPTH + 2)
    rabbet_depth = FRAME_DEPTH - LIP
    rabbet = bd.Pos(0, 0, Z_BACK + rabbet_depth / 2 - 0.5) * bd.Box(INNER_W, INNER_H, rabbet_depth + 1)
    blank = outer - opening - rabbet
    # kosina oko otvora ogledala (sjena ivice izgleda čisto, bez iverja)
    rim = [e for e in blank.edges().filter_by(bd.GeomType.LINE)
           if abs(e.center().Z) < 1e-3 and abs(abs(e.center().X) - OPEN_W / 2) < 1e-3 or
           abs(e.center().Z) < 1e-3 and abs(abs(e.center().Y) - OPEN_H / 2) < 1e-3]
    return blank.chamfer(OPEN_CHAMFER, None, rim)




def _mitre_sector(which):
    # trapez: spoljna ivica + unutrašnja ivica otvora; dijagonale idu ugao-ugao (45° jer su sve 4 letve iste širine)
    pts = {
        "top": [(-HX, HY), (HX, HY), (OX, OY), (-OX, OY)],
        "bottom": [(-HX, -HY), (-OX, -OY), (OX, -OY), (HX, -HY)],
        "left": [(-HX, -HY), (-HX, HY), (-OX, OY), (-OX, -OY)],
        "right": [(HX, -HY), (OX, -OY), (OX, OY), (HX, HY)],
    }[which]
    face = bd.Polygon(*pts, align=None).face()
    if face.normal_at().Z < 0:
        face = bd.Polygon(*reversed(pts), align=None).face()
    return bd.Pos(0, 0, Z_BACK - 1) * bd.extrude(face, FRAME_DEPTH + 2)


def frame_strip_body(which):
    strip = _frame_blank() & _mitre_sector(which)
    if which == "top":
        # džep za radar iz pozadine, ostaje RADAR_FRONT_WOOD drveta ispred antene
        pocket = bd.Pos(RADAR_X, WOOD_MID, Z_BACK + RADAR_POCKET_DEPTH / 2) * bd.Box(
            RADAR_POCKET, RADAR_POCKET, RADAR_POCKET_DEPTH)
        groove_len = (WOOD_MID - RADAR_POCKET / 2) - IY + 1
        groove = bd.Pos(RADAR_X, IY - 1 + groove_len / 2, Z_BACK + GROOVE_D / 2) * bd.Box(
            GROOVE_W, groove_len, GROOVE_D)
        strip = strip - pocket - groove
        for x in TOP_VENTS_X:
            strip -= bd.Pos(x, WOOD_MID, VENT_Z) * bd.Rot(90, 0, 0) * bd.Cylinder(VENT_D / 2, WOOD + 4)
    if which == "bottom":
        for x in BOTTOM_VENTS_X:
            strip -= bd.Pos(x, -WOOD_MID, VENT_Z) * bd.Rot(90, 0, 0) * bd.Cylinder(VENT_D / 2, WOOD + 4)
        for x in DHT_VENTS_X:
            strip -= bd.Pos(x, -WOOD_MID, -29.0) * bd.Rot(90, 0, 0) * bd.Cylinder(DHT_VENT_D / 2, WOOD + 4)
    strip.label = f"letva_{which}"
    strip.color = C_WOOD
    return strip


@model
def letva_gornja():
    return frame_strip_body("top")


@model
def letva_donja():
    return frame_strip_body("bottom")


@model
def letva_lijeva():
    return frame_strip_body("left")


@model
def letva_desna():
    return frame_strip_body("right")


# --- poleđina ----------------------------------------------------------------
GROMMET_X = 130.0
GROMMET_Y = 120.0


def back_screw_points():
    pts = []
    xs = WOOD_MID_X
    for y in (-300.0, -100.0, 100.0, 300.0):
        pts += [(-xs, y), (xs, y)]
    for x in (-180.0, 0.0, 180.0):
        pts += [(x, -WOOD_MID), (x, WOOD_MID)]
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


# --- francuska letvica (par) ---------------------------------------------------
Z_PANEL_BACK = Z_BACK - BACK_T          # -49
Z_WALL = Z_PANEL_BACK - CLEAT_T         # -67
CLEAT_TOP = BACK_H / 2                  # 381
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
    return _cleat_from_yz(pts, "letvica_ogledalo")


@model
def letvica_zid():
    bottom = CLEAT_WALL_LOW - CLEAT_H + CLEAT_T
    pts = [(bottom, Z_WALL), (CLEAT_WALL_LOW, Z_WALL), (CLEAT_MIRROR_BOTTOM, Z_PANEL_BACK),
           (bottom, Z_PANEL_BACK)]
    return _cleat_from_yz(pts, "letvica_zid")


if __name__ == "__main__":
    letva_gornja()
    letva_donja()
    letva_lijeva()
    letva_desna()
    poledjina()
    letvica_ogledalo()
    letvica_zid()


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
