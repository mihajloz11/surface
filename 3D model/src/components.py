"""Kupljeni dijelovi kao pojednostavljeni modeli (za provjeru prostora, ne za izradu)."""
import build123d as bd
from cad import model

from spec import *  # noqa: F401,F403


@model
def staklo():
    g = bd.Pos(0, 0, (Z_GLASS_FRONT + Z_GLASS_BACK) / 2) * bd.Box(GLASS_W, GLASS_H, GLASS_T)
    g.label = "staklo"
    g.color = C_GLASS
    return g


def screen_local():
    """Ekran u lokalnim koordinatama: lice LCD-a na z=0, PCB ide ka -z."""
    lcd = bd.Pos(0, 0, -LCD_T / 2) * bd.Box(LCD_W, LCD_H, LCD_T)
    lcd.label, lcd.color = "lcd", C_LCD
    active = bd.Pos(ACTIVE_DX, ACTIVE_DY, 0.05) * bd.Box(ACTIVE_W, ACTIVE_H, 0.1)
    active.label, active.color = "aktivna_zona", "#24323d"
    pcb_z = -LCD_T - 1.0 - 0.8
    pcb = bd.Pos(0, 0, pcb_z) * bd.Box(LCD_W, LCD_H, 1.6)
    pcb.label, pcb.color = "pcb", C_PCB
    # ESP32-S3 modul + oklop (pretpostavljen položaj)
    module_h = STACK_T - (LCD_T + 1.0 + 1.6)
    module = bd.Pos(-40, 10, pcb_z - 0.8 - module_h / 2) * bd.Box(18, 25.5, module_h)
    module.label, module.color = "esp32_s3_modul", "#b8b8b8"
    # dva USB-C konektora na donjoj ivici (MJERI: tačan položaj sa ploče)
    usbs = []
    for i, x in enumerate((25.0, 50.0)):
        u = bd.Pos(x, -LCD_H / 2 + 3.0, pcb_z - 0.8 - 1.6) * bd.Box(9.0, 7.5, 3.2)
        u.label, u.color = f"usb_c_{i + 1}", "#c0c0c0"
        usbs.append(u)
    return bd.Compound(children=[lcd, active, pcb, module, *usbs], label="waveshare_esp32_s3_lcd_7")


@model
def ekran():
    return screen_local()


def radar_local():
    """HMMD: antena (lice) na z=0, J2 igle sa zadnje strane gore."""
    pcb = bd.Pos(0, 0, -RADAR_T / 2) * bd.Box(RADAR_W, RADAR_H, RADAR_T)
    pcb.label, pcb.color = "hmmd_pcb", C_PCB
    hdr = bd.Pos(0, RADAR_H / 2 - 2.5, -RADAR_T - 1.25) * bd.Box(12.7, 2.5, 2.5)
    hdr.label, hdr.color = "hmmd_j2", "#111111"
    return bd.Compound(children=[pcb, hdr], label="hmmd_radar")


@model
def radar():
    return radar_local()


def dht_local():
    """DHT11 modul: senzor (lice) na z=0, PCB iza, 3 igle na kraju -x."""
    body = bd.Pos(4, 0, -DHT_BODY_T / 2) * bd.Box(DHT_BODY_W, DHT_BODY_H, DHT_BODY_T)
    body.label, body.color = "dht11_kucica", "#3d7fd6"
    pcb = bd.Pos(0, 0, -DHT_BODY_T - 0.8) * bd.Box(DHT_PCB_W, DHT_PCB_H, 1.6)
    pcb.label, pcb.color = "dht11_pcb", "#1d4f9e"
    pins = bd.Pos(-DHT_PCB_W / 2 - 3.0, 0, -DHT_BODY_T - 0.8) * bd.Box(6.0, 7.6, 2.5)
    pins.label, pins.color = "dht11_igle", "#111111"
    return bd.Compound(children=[body, pcb, pins], label="dht11")


@model
def dht11():
    return dht_local()


if __name__ == "__main__":
    staklo()
    ekran()
    radar()
    dht11()
