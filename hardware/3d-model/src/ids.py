"""Ispiše id svakog modela (za cad model snapshot/export/dfm)."""
import components
import printed
import wood

MODELS = {
    "wood": [wood.letva_gornja, wood.letva_donja, wood.letva_lijeva, wood.letva_desna,
             wood.poledjina, wood.letvica_ogledalo, wood.letvica_zid],
    "components": [components.staklo, components.ekran, components.radar, components.dht11],
    "printed": [printed.nosac_ekrana, printed.stezaljka_ekrana, printed.drzac_stakla,
                printed.nosac_radara, printed.nosac_dht11, printed.okvir_otvora,
                printed.poklopac_otvora, printed.uvodnica_usb, printed.odstojnik_zid,
                printed.kopca_kabla, printed.podmetac_stakla],
}

if __name__ == "__main__":
    for group, fns in MODELS.items():
        for fn in fns:
            h = fn()
            print("ID", group, h.name, h.id)
