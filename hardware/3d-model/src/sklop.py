"""Kompletan sklop ogledala Surface 50×70 (sve na svom mjestu)."""
import build123d as bd
from cad import model

import components as C
import printed as P
import wood as W
from spec import *  # noqa: F401,F403

Z_CRADLE_FRONT = Z_GLASS_BACK - VHB_T
Z_LCD_FRONT = Z_CRADLE_FRONT - CR_LEDGE
Z_BOSS_TOP = Z_CRADLE_FRONT - CR_BOSS_H
FLIP = bd.Rot(180, 0, 0)

GLASS_CLIP_X = (-180.0, 180.0)        # gornja i donja letva
GLASS_CLIP_Y = (-220.0, 220.0)        # lijeva i desna letva
SETTING_BLOCK_X = (-150.0, 150.0)
BUMPER_X = (-220.0, 220.0)
CABLE_CLIP_LEFT_Y = (-250.0, -50.0, 150.0)
CABLE_CLIP_BOTTOM_X = (-140.0, -220.0)


def on_plane(shape, origin, x_dir, z_dir, label):
    s = bd.Location(bd.Plane(origin=origin, x_dir=x_dir, z_dir=z_dir)) * shape
    s.label = label
    return s


def glass_clips(clip):
    out = []
    zf = Z_GLASS_BACK - GC_PAD
    for i, x in enumerate(GLASS_CLIP_X):
        out.append(on_plane(clip, (x, INNER_H / 2, zf), (-1, 0, 0), (0, -1, 0), f"drzac_stakla_gore_{i + 1}"))
        out.append(on_plane(clip, (x, -INNER_H / 2, zf), (1, 0, 0), (0, 1, 0), f"drzac_stakla_dole_{i + 1}"))
    for i, y in enumerate(GLASS_CLIP_Y):
        out.append(on_plane(clip, (INNER_W / 2, y, zf), (0, 1, 0), (-1, 0, 0), f"drzac_stakla_desno_{i + 1}"))
        out.append(on_plane(clip, (-INNER_W / 2, y, zf), (0, -1, 0), (1, 0, 0), f"drzac_stakla_lijevo_{i + 1}"))
    return out


@model
def sklop():
    # --- ram i staklo
    frame = bd.Compound(children=[W.letva_gornja().shape, W.letva_donja().shape,
                                  W.letva_lijeva().shape, W.letva_desna().shape], label="ram")
    glass = C.staklo().shape
    blocks = [on_plane(P.podmetac_stakla().shape, (x, -INNER_H / 2, (Z_GLASS_FRONT + Z_GLASS_BACK) / 2),
                       (1, 0, 0), (0, 1, 0), f"podmetac_stakla_{i + 1}")
              for i, x in enumerate(SETTING_BLOCK_X)]
    clips = glass_clips(P.drzac_stakla().shape)
    glass_grp = bd.Compound(children=[glass, *blocks, *clips], label="staklo_i_drzaci")

    # --- ekran
    cradle = bd.Pos(SCREEN_CX, SCREEN_CY, Z_CRADLE_FRONT) * FLIP * P.nosac_ekrana().shape
    cradle.label = "nosac_ekrana"
    screen = bd.Pos(SCREEN_CX, SCREEN_CY, Z_LCD_FRONT) * C.ekran().shape
    screen.label = "ekran"
    bar = P.stezaljka_ekrana().shape
    bars = []
    for i, sy in enumerate((1, -1)):
        b = bd.Pos(SCREEN_CX, SCREEN_CY + sy * CR_BOSS_Y, Z_BOSS_TOP) * FLIP * bar
        b.label = f"stezaljka_ekrana_{i + 1}"
        bars.append(b)
    screen_grp = bd.Compound(children=[cradle, screen, *bars], label="ekran_sklop")

    # --- senzori
    rh = bd.Pos(RADAR_X, W.WOOD_MID, Z_BACK) * P.nosac_radara().shape
    rh.label = "nosac_radara"
    rb = bd.Pos(RADAR_X, W.WOOD_MID, Z_BACK + P.RH_LEN - P.RH_SEAT + RADAR_T) * C.radar().shape
    rb.label = "radar_hmmd"
    zc = -29.0
    dh = on_plane(P.nosac_dht11().shape, (DHT_X, -INNER_H / 2 + P.DH_T, zc), (1, 0, 0), (0, -1, 0),
                  "nosac_dht11")
    dm = on_plane(C.dht11().shape, (DHT_X + 7.0, -INNER_H / 2 + 1.0, zc), (1, 0, 0), (0, -1, 0), "dht11")
    kc = P.kopca_kabla().shape
    cable_clips = [on_plane(kc, (-INNER_W / 2, y, -35.0), (0, 0, 1), (1, 0, 0), f"kopca_kabla_lijevo_{i + 1}")
                   for i, y in enumerate(CABLE_CLIP_LEFT_Y)]
    cable_clips += [on_plane(kc, (x, -INNER_H / 2, -35.0), (0, 0, 1), (0, 1, 0), f"kopca_kabla_dole_{i + 1}")
                    for i, x in enumerate(CABLE_CLIP_BOTTOM_X)]
    sensors = bd.Compound(children=[rh, rb, dh, dm, *cable_clips], label="senzori_i_kablovi")

    # --- poleđina
    back = W.poledjina().shape
    ring = bd.Pos(SCREEN_CX, SCREEN_CY, Z_BACK) * P.okvir_otvora().shape
    ring.label = "okvir_otvora"
    cover = bd.Pos(SCREEN_CX, SCREEN_CY, Z_BACK - BACK_T) * FLIP * P.poklopac_otvora().shape
    cover.label = "poklopac_otvora"
    grom = bd.Pos(W.GROMMET_X, W.GROMMET_Y, Z_BACK - BACK_T - 2.0) * P.uvodnica_usb().shape
    grom.label = "uvodnica_usb"
    back_grp = bd.Compound(children=[back, ring, cover, grom], label="poledjina_sklop")

    # --- kačenje
    bump = P.odstojnik_zid().shape
    bumpers = []
    for i, x in enumerate(BUMPER_X):
        b = bd.Pos(x, -W.WOOD_MID, Z_BACK - BACK_T) * FLIP * bump
        b.label = f"odstojnik_zid_{i + 1}"
        bumpers.append(b)
    hang = bd.Compound(children=[W.letvica_ogledalo().shape, W.letvica_zid().shape, *bumpers],
                       label="kacenje")

    return bd.Compound(children=[frame, glass_grp, screen_grp, sensors, back_grp, hang], label="surface_50x70")


@model
def sklop_uspravno():
    """Isti sklop, uspravan (Z gore) samo za slike: lice ogledala gleda ka -Y."""
    s = bd.Rot(90, 0, 0) * sklop().shape
    s.label = "surface_50x70"
    return s


if __name__ == "__main__":
    sklop()
    sklop_uspravno()
