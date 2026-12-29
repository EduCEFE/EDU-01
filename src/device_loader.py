import json

from pathlib import Path

from .magic_home_device import MagicHomeDevice


def load_devices():
    config_path = (
        Path(__file__).resolve().parent.parent
        / "config"
        / "devices.json"
    )

    devices = {}

    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)

    for item in config:

        name = item["name"]
        ip = item["ip"]
        device_type = item["type"]
        group = item.get("group")

        try:
            if device_type == "magic_home":
                
                devices[name] = MagicHomeDevice(name, ip, group)

                print(f"[OK] Dispositivo conectado: {name}")

        except Exception as error:
            print(f"[ERROR] No se pudo conectar {name}: {error}")

    return devices