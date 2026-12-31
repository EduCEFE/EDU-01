from .device import Device
from concurrent.futures import ThreadPoolExecutor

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

            device = " ".join(parts[1:])

            if action == "encender":
                new_state = "encendido"
            elif action == "apagar":
                new_state = "apagado"

            return self.change_target_state(device, new_state)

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

        if device not in self.devices:
            return f"No conozco el dispositivo {device}"

        selected_device = self.devices[device]

        if (
            selected_device.protected
            and new_state == "apagado"
        ):
            return (
                f"No puedo apagar {device}. "
                "Es un dispositivo protegido."
            )

        try:
            if hasattr(selected_device, "refresh_state"):
                selected_device.refresh_state()

            if selected_device.state == new_state:
                return f"El dispositivo {device} ya se encuentra {new_state}."

            if new_state == "encendido":
                selected_device.turn_on()
            else:
                selected_device.turn_off()

            if selected_device.state != new_state:
                return f"No pude confirmar el nuevo estado de {device}."

            return f"Se actualizo el estado de {device} a {new_state}"

        except Exception as error:
            return f"Error al controlar {device}: {error}"

    def get_groups(self):

        groups = {}

        for name, device in self.devices.items():

            if device.group is not None:

                if device.group not in groups:
                    groups[device.group] = []

                groups[device.group].append(name)

        return groups

    def change_group_state(self, group, new_state):

        if new_state not in {"encendido", "apagado"}:
            return f"Estado no válido: {new_state}"

        groups = self.get_groups()

        if group == "todo":

            device_names = [
                name
                for name, device in self.devices.items()
                if device.device_type == "light"
            ]

        elif group in groups:
            device_names = groups[group]

        else:
            return f"No conozco el grupo {group}"

        if not device_names:
            return "No hay dispositivos disponibles."

        with ThreadPoolExecutor(max_workers=5) as executor:

            futures = [
                executor.submit(
                    self.change_device_state,
                    name,
                    new_state
                )
                for name in device_names
            ]

            results = [
                future.result()
                for future in futures
            ]

        return "\n".join(results)

    def change_target_state(self, target, new_state):

        if target in self.devices:

            return self.change_device_state(
                target, new_state
            )

        if target == "todo" or target in self.get_groups():

            return self.change_group_state(
                target, new_state
            )

        return f"No conozco el dispositivo {target}"
