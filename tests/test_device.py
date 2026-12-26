import unittest

from src.device import Device


class TestDevice(unittest.TestCase):

    def test_estado_inicial(self):
        device = Device("luz")
        self.assertEqual(device.state, "apagado")

    def test_turn_on(self):
        device = Device("luz")
        device.turn_on()
        self.assertEqual(device.state, "encendido")

    def test_turn_off(self):
        device = Device("luz")
        device.turn_on()
        device.turn_off()
        self.assertEqual(device.state, "apagado")

    def test_is_on_true(self):
        device = Device("luz")
        device.turn_on()
        self.assertTrue(device.is_on())

    def test_is_on_false(self):
        device = Device("luz")
        self.assertFalse(device.is_on())

    def test_toggle_on(self):
        device = Device("luz")
        device.toggle()
        self.assertTrue(device.is_on())

    def test_toggle_off(self):
        device = Device("luz")
        device.turn_on()
        device.toggle()
        self.assertFalse(device.is_on())