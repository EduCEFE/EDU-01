import unittest

from src.assistant import Assistant

class TestAssistant(unittest.TestCase):
    def test_encender_luz(self):
        liz = Assistant("LIZ")
        response = liz.respond_to_command("encender luz")

        self.assertEqual(liz.devices["luz"].state, "encendido")

    def test_dispositivo_desconocido(self):
        liz = Assistant("LIZ")
        liz.respond_to_command("encender tele")
        self.assertNotIn("tele", liz.devices)

    def test_encender_dispositivo_ya_encendido(self):
        liz = Assistant("LIZ")
        liz.respond_to_command("encender luz")
        response = liz.respond_to_command("encender luz")
        self.assertEqual(response, "El dispositivo luz ya se encuentra encendido.")

    def test_comando_sin_dispositivo(self):
        liz = Assistant("LIZ")
        response = liz.respond_to_command("encender")
        self.assertEqual(response, "Necesito saber qué dispositivo quieres encender")

    def test_comando_vacio(self):
        liz = Assistant("LIZ")
        response = liz.respond_to_command("")
        self.assertEqual(response, "No recibí ningún comando.")

    def test_apagar_luz(self):
        liz = Assistant("LIZ")
        liz.respond_to_command("encender luz")
        liz.respond_to_command("apagar luz")
        self.assertEqual(liz.devices["luz"].state, "apagado")

    def test_estado(self):
        liz = Assistant("LIZ")
        liz.respond_to_command("encender luz")
        liz.respond_to_command("apagar lampara")
        response = liz.respond_to_command("estado")
        self.assertEqual(liz.command_count, 3)
        self.assertIn("Nombre: LIZ", response)
        self.assertIn("Comandos recibidos: 3", response)
        self.assertIn("lampara: apagado", response)
        self.assertIn("luz: encendido", response)

    def test_estado_invalido(self):
        liz = Assistant("LIZ")

        response = liz.change_device_state("luz", "suspendido")

        self.assertEqual(response, "Estado no válido: suspendido")
        self.assertEqual(liz.devices["luz"].state, "apagado")