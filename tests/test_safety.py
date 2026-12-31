import unittest

from src.assistant import Assistant
from src.device import Device


class TestSafety(unittest.TestCase):

    def setUp(self):

        self.liz = Assistant("LIZ")

        self.liz.devices = {
            "cama 1": Device(
                "cama 1",
                group="cama"
            ),

            "cargador": Device(
                "cargador",
                device_type="switch"
            ),

            "computadora": Device(
                "computadora",
                device_type="switch",
                protected=True
            )
        }

    def test_protected_device_cannot_turn_off(self):

        computer = self.liz.devices["computadora"]

        computer.turn_on()

        response = self.liz.respond_to_command(
            "apagar computadora"
        )

        self.assertTrue(computer.is_on())

        self.assertIn("protegido", response)

    def test_protected_device_can_turn_on(self):

        self.liz.respond_to_command(
            "encender computadora"
        )

        self.assertTrue(
            self.liz.devices["computadora"].is_on()
        )

    def test_turn_off_all_only_lights(self):

        for device in self.liz.devices.values():
            device.turn_on()

        self.liz.respond_to_command("apagar todo")

        self.assertFalse(
            self.liz.devices["cama 1"].is_on()
        )

        self.assertTrue(
            self.liz.devices["cargador"].is_on()
        )

        self.assertTrue(
            self.liz.devices["computadora"].is_on()
        )

    def test_turn_on_all_only_lights(self):

        self.liz.respond_to_command("encender todo")

        self.assertTrue(
            self.liz.devices["cama 1"].is_on()
        )

        self.assertFalse(
            self.liz.devices["cargador"].is_on()
        )

        self.assertFalse(
            self.liz.devices["computadora"].is_on()
        )

    def test_unprotected_switch_can_turn_off(self):

        charger = self.liz.devices["cargador"]

        charger.turn_on()

        self.liz.respond_to_command(
            "apagar cargador"
        )

        self.assertFalse(charger.is_on())


if __name__ == "__main__":
    unittest.main()