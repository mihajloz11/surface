# Config

- `schema/mirror-config.schema.json`: ugovor između firmware-a (C), Linux verzije (B) i config stranice sa telefona. Vidi [ADR 0003](../docs/odluke/0003-zajednicki-config-i-mqtt.md).
- `profiles/`: jedan JSON po ogledalu/kupcu. `default.json` je moje ogledalo.

Validacija lokalno:

```bash
pipx run check-jsonschema --schemafile config/schema/mirror-config.schema.json config/profiles/*.json
```

Lozinke (Wi-Fi, MQTT) ne idu u git, unose se preko config stranice i ostaju samo na uređaju.
