"""Složene ploče za štampu (220 × 220): svi dijelovi u tačnim količinama, spremni za slicer.

cad run src/ploce.py  ->  za-stampu/ploce/ploca_N.3mf i .stl
"""
from pathlib import Path

import build123d as bd
from cad import model

import printed as P

BED = 220.0
MARGIN = 3.0       # od ivice podloge
GAP = 5.0          # između dijelova

ROOT = Path(__file__).resolve().parent.parent

# (dio, količina, ploča). Ploče su grupisane po postavkama štampe.
PLAN = {
    1: [(P.nosac_ekrana, 1), (P.stezaljka_ekrana, 2)],
    2: [(P.okvir_otvora, 1)],
    3: [(P.drzac_stakla, 8), (P.nosac_radara, 1), (P.nosac_dht11, 1),
        (P.uvodnica_usb, 1), (P.kopca_kabla, 3), (P.podmetac_stakla, 2)],
    4: [(P.poklopac_otvora, 1)],
    5: [(P.ugaonik_kutije, 4), (P.odstojnik_zid, 2)],
}


def _pack(items):
    """Jednostavno slaganje u redove (shelf), najviši dijelovi prvi."""
    shapes = []
    for fn, qty in items:
        s = fn().shape
        for i in range(qty):
            shapes.append((fn.__name__, i + 1, s))
    shapes.sort(key=lambda t: -t[2].bounding_box().size.Y)
    placed, x, y, row_h = [], MARGIN, MARGIN, 0.0
    for name, i, s in shapes:
        bb = s.bounding_box()
        w, h = bb.size.X, bb.size.Y
        if x + w > BED - MARGIN:
            x, y, row_h = MARGIN, y + row_h + GAP, 0.0
        if y + h > BED - MARGIN:
            raise ValueError(f"{name} ne staje na ploču")
        p = bd.Pos(x - bb.min.X, y - bb.min.Y, -bb.min.Z) * s
        p.label = f"{name}_{i}"
        placed.append(p)
        x += w + GAP
        row_h = max(row_h, h)
    return placed


def _plate(n):
    c = bd.Compound(children=_pack(PLAN[n]), label=f"ploca_{n}")
    return c


@model
def ploca_1():
    return _plate(1)


@model
def ploca_2():
    return _plate(2)


@model
def ploca_3():
    return _plate(3)


@model
def ploca_4():
    return _plate(4)


@model
def ploca_5():
    return _plate(5)


if __name__ == "__main__":
    out = ROOT / "za-stampu/ploce"
    for fn in (ploca_1, ploca_2, ploca_3, ploca_4, ploca_5):
        bb = fn().shape.bounding_box()
        print(fn.__name__, f"{bb.max.X:.1f} x {bb.max.Y:.1f} x {bb.max.Z:.1f}")
        model.export(fn, out / f"{fn.__name__}.3mf", out / f"{fn.__name__}.stl", tolerance=0.02)
