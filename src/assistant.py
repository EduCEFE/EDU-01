from .device import Device

class Assistant:
    def __init__(self, name):
        self.name = name
        self.command_count = 0

        self.devices = {
            "luz": Device("luz"),
            "lampara": Device("lampara"),
            "ventilador": Device("ventilador")
        }

    def respond_to_command(self, command):
        self.command_count += 1

        parts = command.split() 

        if not parts:
            return "No recibí ningún comando."
        
        action = parts[0]

        if command == "hola":
            return "¡Hola! ¿Cómo estás?"

        elif command == "estado":
            return self.get_status()

        elif command == "salir":
            return "Hasta luego, Eduardo."

        elif command == "comandos":
            return f"He recibido {self.command_count} comandos."

        elif action in {"encender", "apagar"}  :

            if len(parts) < 2:
                return f"Necesito saber qué dispositivo quieres {action}"

            device = parts[1]

            if action == "encender":
                new_state = "encendido"
            elif action == "apagar":
                new_state = "apagado"

            return self.change_device_state(device, new_state)

        else:
            return "No reconozco ese comando todavía."



    def get_status(self):
        status = ""

        for key, value in self.devices.items():
            status += f"{key}: {value.state}\n"

        return f"Nombre: {self.name}\nComandos recibidos: {self.command_count}\nDispositivos:\n{status}"
        

    def change_device_state(self, device, new_state):

        if new_state not in {"encendido", "apagado"}:
            return f"Estado no válido: {new_state}"

        if device in self.devices:
            selected_device = self.devices[device]

            if selected_device.state == new_state:
                return f"El dispositivo {device} ya se encuentra {new_state}."

            if new_state == "encendido":
                selected_device.turn_on()
            elif new_state == "apagado":
                selected_device.turn_off()

            return f"Se actualizo el estado de {device} a {new_state}"

        return f"No conozco el dispositivo {device}"

