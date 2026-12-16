"""PDF crteži za stolara: cad run src/crtezi.py"""
from cad.eng_drawing import Sheet, eng_drawing

import wood as W
from spec import *  # noqa: F401,F403

NOTES_STRIP = [
    "DRVO: HRAST/JASEN/BUKVA, SUVO. 4 LETVE SPOJ POD 45 DEG, LIJEPLJENO + 2 MOZDANIKA 8 MM PO UGLU.",
    f"FALC {RABBET:g} x {FRAME_DEPTH - LIP:g} MM SA ZADNJE STRANE, PREDNJI RUB {LIP:g} MM.",
    "UNUTRASNJOST FALCA I SVE SKRIVENE POVRSINE MAT CRNO.",
    f"SPOLJNA PREDNJA IVICA ZAOBLJENA R{FRONT_ROUND:g}, IVICA OTVORA KOSINA {OPEN_CHAMFER:g} x 45 DEG.",
    "ISPRED RADARA SAMO DRVO: BEZ METALA, BEZ METALIK BOJE/LAKA.",
]


@eng_drawing(out="../za-stolara/PDF/letva_gornja.pdf")
def crtez_gornja():
    part = W.letva_gornja().shape
    s = Sheet("A3", scale=0.5, title="SURFACE LETVA GORNJA", part_number="SRF-W01", material="DRVO",
              revision="A", notes=NOTES_STRIP + ["DZEP 26x26 DUBINE 40 SA ZADNJE STRANE (RADAR), ZID ISPRED 5 MM.",
                                                 "4 RUPE D8 ODOZGO U SUPLJINU NA X = -100/-60/+60/+100 OD SREDINE, 28 MM OD PREDNJE STRANE.", "KANAL 8x6 OD DZEPA DO FALCA (ZICE RADARA). DZEP NA SREDINI LETVE."])
    top, front, right, iso = s.three_views(part, iso=True)
    top.overall()
    front.overall()
    return s


@eng_drawing(out="../za-stolara/PDF/letva_donja.pdf")
def crtez_donja():
    part = W.letva_donja().shape
    s = Sheet("A3", scale=0.5, title="SURFACE LETVA DONJA", part_number="SRF-W02", material="DRVO",
              revision="A", notes=NOTES_STRIP[:3] + ["3 RUPE D8 ODOZDO U SUPLJINU NA X = +40/+80/+120 OD SREDINE (28 MM OD PREDNJE STRANE).", "3 RUPE D6 ZA DHT11 NA X = -99/-90/-81 (29 MM OD PREDNJE STRANE)."])
    top, front, right, iso = s.three_views(part, iso=True)
    top.overall()
    front.overall()
    return s


@eng_drawing(out="../za-stolara/PDF/letva_bocna_x2.pdf")
def crtez_bocna():
    part = W.letva_lijeva().shape
    s = Sheet("A2", scale=0.25, title="SURFACE LETVA BOCNA (2 KOM)", part_number="SRF-W03", material="DRVO",
              revision="A", notes=NOTES_STRIP[:3])
    top, front, right, iso = s.three_views(part, iso=True)
    top.overall()
    right.overall()
    return s


@eng_drawing(out="../za-stolara/PDF/poledjina.pdf")
def crtez_poledjina():
    part = W.poledjina().shape
    s = Sheet("A2", scale=0.25, title="SURFACE POLEDJINA", part_number="SRF-W04", material="HDF/SPERPLOCA 4 MM",
              revision="A", notes=["UNUTRASNJA STRANA MAT CRNO.", "14 RUPA D3,5 ZA VIJKE 3x16 U RAM.",
                                   f"OTVOR {HATCH_W:g}x{HATCH_H:g} ZA SERVIS, 4 RUPE D3,4 (M3).",
                                   f"RUPA D{GROMMET_HOLE:g} ZA USB KABL.", "DXF: za-stolara/DXF/poledjina_562x762.dxf"])
    v = s.view(part, "top", at=(250, 230))
    v.overall()
    return s


if __name__ == "__main__":
    crtez_gornja()
    crtez_donja()
    crtez_bocna()
    crtez_poledjina()
