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
        protocol = item["type"]

        group = item.get("group")

        device_type = item.get(
            "device_type", "light"
        )

        protected = item.get(
            "protected", False
        )

        try:

            if protocol == "magic_home":

                devices[name] = MagicHomeDevice(
                    name=name,
                    ip=ip,
                    group=group,
                    device_type=device_type,
                    protected=protected
                )

                print(
                    f"[OK] Dispositivo conectado: {name}"
                )

        except Exception as error:

            print(
                f"[ERROR] No se pudo conectar "
                f"{name}: {error}"
            )

    return devices