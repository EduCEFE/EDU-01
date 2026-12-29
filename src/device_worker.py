from PySide6.QtCore import QObject, Signal, Slot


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
            for name, device in self.liz.devices.items():

                try:
                    if hasattr(device, "refresh_state"):
                        device.refresh_state()

                except Exception as error:
                    device.state = "desconectado"

                    print(f"[ERROR] {name}: {error}")

            self.refresh_finished.emit(
                self.get_device_states()
            )

        except Exception as error:
            self.error_occurred.emit(str(error))