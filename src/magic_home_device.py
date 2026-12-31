import time

from flux_led import WifiLedBulb
from .device import Device


class MagicHomeDevice(Device):

    def __init__(
        self,
        name,
        ip,
        group=None,
        device_type="light",
        protected=False
    ):
        super().__init__(
            name,
            group,
            device_type,
            protected
        )

        self.ip = ip
        self.bulb = WifiLedBulb(ip)

        self.refresh_state()

    def refresh_state(self):

        self.bulb.refreshState()

        if self.bulb.isOn():
            self.state = "encendido"
        else:
            self.state = "apagado"

    def turn_on(self):

        self.bulb.turnOn()

        time.sleep(0.5)

        self.refresh_state()

    def turn_off(self):

        self.bulb.turnOff()

        time.sleep(0.5)

        self.refresh_state()