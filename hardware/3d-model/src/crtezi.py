"""PDF crteži za ram koji praviš sam: cad run src/crtezi.py"""
from cad.eng_drawing import Sheet, eng_drawing

import wood as W
from spec import *  # noqa: F401,F403

OUT = "../za-stolara/PDF"
NOTES_FACE = [
    f"LETVA {FACE_T:g} x {FACE_W:g} MM (SMRCA/BOR RENDISANA ILI HRAST). GERING 45 DEG NA OBA KRAJA.",
    "DUZA MJERA = SPOLJNA IVICA. REZ GERUNG TESTEROM, PROBAJ NA OTPATKU.",
    f"SPOLJNA PREDNJA IVICA ZAOBLJENA R{FRONT_ROUND:g}, IVICA OTVORA OBORENA {OPEN_CHAMFER:g} MM (BRUSNI BLOK).",
    "PILOT RUPE D2,5 DUBINE 9 SA ZADNJE STRANE PREKO RUPA U KUTIJI (BUSI KAD SU LIJEPLJENI).",
]
NOTES_BOX = [
    f"LETVA {BOX_T:g} x {BOX_D:g} MM. GERING 45 DEG NA OBA KRAJA, DUZA MJERA = SPOLJNA IVICA.",
    "RUPE D4,5 KROZ, UPUSTENE D9 SA ZADNJE STRANE: VIJCI 4 x 50 U LICE.",
    "UNUTRASNJA STRANA MAT CRNO.",
]


@eng_drawing(out=f"{OUT}/01_lice_gornje_donje.pdf")
def crtez_lice_gd():
    part = W.lice_gornje().shape
    s = Sheet("A3", scale=0.5, title="SURFACE LICE GORNJE (DONJE ISTO BEZ DZEPA)", part_number="SRF-W01",
              material="DRVO", revision="B",
              notes=NOTES_FACE + [f"SAMO GORNJE: DZEP D{RADAR_HOLE_D:g} DUBINE {RADAR_FACE_DEPTH:g} SA ZADNJE STRANE NA SREDINI,",
                                  f"{BOX_MID_Y - OPEN_H / 2:g} MM OD UNUTRASNJE IVICE. OSTAJE {RADAR_FRONT_WOOD:g} MM DRVETA (RADAR)."])
    top, front, right, iso = s.three_views(part, iso=True)
    top.overall()
    front.overall()
    return s


@eng_drawing(out=f"{OUT}/02_lice_bocno_x2.pdf")
def crtez_lice_b():
    part = W.lice_lijevo().shape
    s = Sheet("A2", scale=0.25, title="SURFACE LICE BOCNO (2 KOM)", part_number="SRF-W02", material="DRVO",
              revision="B", notes=NOTES_FACE)
    top, front, right, iso = s.three_views(part, iso=True)
    top.overall()
    right.overall()
    return s


@eng_drawing(out=f"{OUT}/03_kutija_gornja.pdf")
def crtez_kutija_g():
    part = W.kutija_gornja().shape
    s = Sheet("A3", scale=0.5, title="SURFACE KUTIJA GORNJA", part_number="SRF-W03", material="DRVO",
              revision="B",
              notes=NOTES_BOX + [f"RUPA D{RADAR_HOLE_D:g} KROZ NA SREDINI (RADAR), KANAL {GROOVE_W:g} x {GROOVE_D:g} OD RUPE KA UNUTRA NA ZADNJOJ IVICI.",
                                 f"4 RUPE D{W.VENT_D:g} ODOZGO U SUPLJINU NA X = -100/-60/+60/+100, {abs(W.VENT_Z):g} MM OD LICA RAMA."])
    top, front, right, iso = s.three_views(part, iso=True)
    top.overall()
    front.overall()
    return s


@eng_drawing(out=f"{OUT}/04_kutija_donja.pdf")
def crtez_kutija_d():
    part = W.kutija_donja().shape
    s = Sheet("A3", scale=0.5, title="SURFACE KUTIJA DONJA", part_number="SRF-W04", material="DRVO",
              revision="B",
              notes=NOTES_BOX + [f"3 RUPE D{W.VENT_D:g} ODOZDO NA X = +40/+80/+120 ({abs(W.VENT_Z):g} MM OD LICA RAMA).",
                                 f"3 RUPE D{W.DHT_VENT_D:g} ZA DHT11 NA X = -99/-90/-81 ({abs(W.DHT_Z):g} MM OD LICA RAMA)."])
    top, front, right, iso = s.three_views(part, iso=True)
    top.overall()
    front.overall()
    return s


@eng_drawing(out=f"{OUT}/05_kutija_bocna_x2.pdf")
def crtez_kutija_b():
    part = W.kutija_lijeva().shape
    s = Sheet("A2", scale=0.25, title="SURFACE KUTIJA BOCNA (2 KOM)", part_number="SRF-W05", material="DRVO",
              revision="B", notes=NOTES_BOX)
    top, front, right, iso = s.three_views(part, iso=True)
    top.overall()
    right.overall()
    return s


@eng_drawing(out=f"{OUT}/06_poledjina.pdf")
def crtez_poledjina():
    part = W.poledjina().shape
    s = Sheet("A2", scale=0.25, title="SURFACE POLEDJINA", part_number="SRF-W06", material="HDF/SPERPLOCA 4 MM",
              revision="B", notes=["UNUTRASNJA STRANA MAT CRNO. ISJECI U PRODAVNICI NA MJERU.",
                                   f"{len(W.back_screw_points())} RUPA D3,5 ZA VIJKE 3 x 20 U KUTIJU (NIJEDNA NA RADARU NI ISPOD LETVICE).",
                                   f"OTVOR {HATCH_W:g} x {HATCH_H:g} ZA SERVIS (PLOCA EKRANA IZLAZI KROZ NJEGA), 4 RUPE D3,4 (M3).",
                                   f"RUPA D{GROMMET_HOLE:g} ZA USB KABL.", "DXF: za-stolara/DXF/poledjina_576x776.dxf"])
    v = s.view(part, "top", at=(250, 230))
    v.overall()
    return s


if __name__ == "__main__":
    crtez_lice_gd()
    crtez_lice_b()
    crtez_kutija_g()
    crtez_kutija_d()
    crtez_kutija_b()
    crtez_poledjina()
