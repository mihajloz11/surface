"""Izvoz svih fajlova: cad run src/exports.py (iz foldera 3d-model)."""
from pathlib import Path

from cad import model

import components as C
import printed as P
import wood as W
from sklop import sklop

ROOT = Path(__file__).resolve().parent.parent

# (model, količina) za 3D štampu
PRINTED = [
    (P.nosac_ekrana, 1), (P.stezaljka_ekrana, 2), (P.drzac_stakla, 8), (P.nosac_radara, 1),
    (P.nosac_dht11, 1), (P.okvir_otvora, 1), (P.poklopac_otvora, 1), (P.uvodnica_usb, 1),
    (P.odstojnik_zid, 2), (P.kopca_kabla, 6), (P.podmetac_stakla, 2),
]
WOOD = [W.letva_gornja, W.letva_donja, W.letva_lijeva, W.letva_desna, W.poledjina,
        W.letvica_ogledalo, W.letvica_zid]
BOUGHT = [C.staklo, C.ekran, C.radar, C.dht11]

if __name__ == "__main__":
    model.export(sklop(), ROOT / "STEP/surface_sklop.step", ROOT / "GLB/surface_sklop.glb")
    for fn, qty in PRINTED:
        name = fn.__name__
        model.export(fn, ROOT / f"STEP/print/{name}.step")
        model.export(fn, ROOT / f"za-stampu/STL/{name}_x{qty}.stl", ROOT / f"za-stampu/3MF/{name}_x{qty}.3mf", tolerance=0.02)
    for fn in WOOD:
        model.export(fn, ROOT / f"STEP/drvo/{fn.__name__}.step")
    for fn in BOUGHT:
        model.export(fn, ROOT / f"STEP/kupljeno/{fn.__name__}.step")
    model.export(W.poledjina_2d, ROOT / "za-stolara/DXF/poledjina_562x762.dxf")
