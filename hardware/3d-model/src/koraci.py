"""Slike za uputstvo sklapanja: svaki korak je model sa dijelovima do tog koraka.

cad run src/koraci.py  ->  ids za `cad model snapshot` (vidi src/slike_koraka.sh)
Sklop je okrenut licem na sto (kako se stvarno sklapa), pogled odozgo-pozadi.
"""
import build123d as bd
from cad import model

from sklop import sklop

# (ime, prefiksi labela koji se vide, da li je sklop na stolu licem dole)
STEPS = [
    ("k01_lice", ["lice_"]),
    ("k02_kutija", ["kutija_", "ugaonik_kutije"]),
    ("k03_ram", ["lice_", "kutija_", "ugaonik_kutije"]),
    ("k04_staklo_priprema", ["staklo", "nosac_ekrana"]),
    ("k05_staklo_u_ram", ["lice_", "kutija_", "ugaonik_kutije", "staklo", "podmetac_stakla", "drzac_stakla",
                          "nosac_ekrana"]),
    ("k06_ekran", ["lice_", "kutija_", "ugaonik_kutije", "staklo", "podmetac_stakla", "drzac_stakla",
                   "nosac_ekrana", "ekran", "stezaljka_ekrana"]),
    ("k07_senzori", ["lice_", "kutija_", "ugaonik_kutije", "staklo", "podmetac_stakla", "drzac_stakla",
                     "nosac_ekrana", "ekran", "stezaljka_ekrana", "nosac_radara", "radar_hmmd",
                     "nosac_dht11", "dht11", "kopca_kabla"]),
    ("k08_poledjina", ["lice_", "kutija_", "poledjina", "okvir_otvora", "uvodnica_usb", "nosac_ekrana", "ekran",
                       "stezaljka_ekrana"]),
    ("k09_poklopac_i_kacenje", ["lice_", "kutija_", "poledjina", "poklopac_otvora", "uvodnica_usb",
                                "letvica_ogledalo", "odstojnik_zid"]),
]

TURN = bd.Rot(0, 180, 0)   # lice na sto, poleđina gore


def _leaves(shape):
    kids = list(shape.children) if getattr(shape, "children", None) else []
    if not kids:
        return [shape]
    out = []
    for k in kids:
        out += _leaves(k)
    return out


def step_shape(prefixes):
    keep = []
    for leaf in _leaves(sklop().shape):
        name = leaf.label or ""
        if any(name.startswith(p) for p in prefixes):
            keep.append(leaf)
    c = TURN * bd.Compound(children=keep)
    return c


def _make(name, prefixes):
    def fn():
        c = step_shape(prefixes)
        c.label = name
        return c
    fn.__name__ = name
    return model(fn)


k01_lice, k02_kutija, k03_ram, k04_staklo_priprema, k05_staklo_u_ram, k06_ekran, k07_senzori, \
    k08_poledjina, k09_poklopac_i_kacenje = [_make(n, p) for n, p in STEPS]

if __name__ == "__main__":
    for fn in (k01_lice, k02_kutija, k03_ram, k04_staklo_priprema, k05_staklo_u_ram, k06_ekran,
               k07_senzori, k08_poledjina, k09_poklopac_i_kacenje):
        h = fn()
        print("STEP", fn.__name__, h.id)
