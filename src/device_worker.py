from PySide6.QtCore import QObject, Signal, Slot
from concurrent.futures import ThreadPoolExecutor


class DeviceWorker(QObject):

    command_finished = Signal(str, dict)
    refresh_finished = Signal(dict)
    error_occurred = Signal(str)

    def __init__(self, assistant):
        super().__init__()

        self.liz = assistant

    def get_device_states(self):
        return {
            name: device.state
            for name, device in self.liz.devices.items()
        }

    @Slot(str)
    def execute_command(self, command):

        try:
            response = self.liz.respond_to_command(command)

            self.command_finished.emit(
                response,
                self.get_device_states()
            )

        except Exception as error:
            self.error_occurred.emit(str(error))

    @Slot()
    def refresh_devices(self):

        try:
            with ThreadPoolExecutor(max_workers=5) as executor:

                futures = [
                    executor.submit(
                        self.refresh_single_device,
                        name,
                        device
                    )
                    for name, device in self.liz.devices.items()
                ]

                for future in futures:
                    future.result()

            self.refresh_finished.emit(
                self.get_device_states()
            )

        except Exception as error:
            self.error_occurred.emit(str(error))
    
    def refresh_single_device(self, name, device):

        try:
            if hasattr(device, "refresh_state"):
                device.refresh_state()

        except Exception as error:
            device.state = "desconectado"

            print(f"[ERROR] {name}: {error}")