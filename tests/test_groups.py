import unittest

from src.assistant import Assistant
from src.device import Device


class TestGroups(unittest.TestCase):

    def setUp(self):

        self.liz = Assistant("LIZ")

        self.liz.devices = {
            "cama 1": Device("cama 1", "cama"),
            "cama 3": Device("cama 3", "cama"),
            "escritorio 1": Device(
                "escritorio 1", "escritorio"
            )
        }

    def test_get_groups(self):

        groups = self.liz.get_groups()

        self.assertEqual(
            groups["cama"],
            ["cama 1", "cama 3"]
        )

    def test_encender_grupo(self):

        self.liz.respond_to_command("encender cama")

        self.assertTrue(
            self.liz.devices["cama 1"].is_on()
        )

        self.assertTrue(
            self.liz.devices["cama 3"].is_on()
        )

        self.assertFalse(
            self.liz.devices["escritorio 1"].is_on()
        )

    def test_apagar_grupo(self):

        self.liz.respond_to_command("encender todo")
        self.liz.respond_to_command("apagar cama")

        self.assertFalse(
            self.liz.devices["cama 1"].is_on()
        )

        self.assertFalse(
            self.liz.devices["cama 3"].is_on()
        )

        self.assertTrue(
            self.liz.devices["escritorio 1"].is_on()
        )

    def test_encender_todo(self):

        self.liz.respond_to_command("encender todo")

        for device in self.liz.devices.values():
            self.assertTrue(device.is_on())

    def test_apagar_todo(self):

        self.liz.respond_to_command("encender todo")
        self.liz.respond_to_command("apagar todo")

        for device in self.liz.devices.values():
            self.assertFalse(device.is_on())


if __name__ == "__main__":
    unittest.main()