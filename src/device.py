class Device:

    def __init__(
        self,
        name,
        group=None,
        device_type="light",
        protected=False
    ):
        self.name = name
        self.group = group
        self.device_type = device_type
        self.protected = protected
        self.state = "apagado"

    def turn_on(self):
        self.state = "encendido"

    def turn_off(self):
        self.state = "apagado"

    def is_on(self):
        return self.state == "encendido"

    def toggle(self):
        if self.is_on():
            self.turn_off()
        else:
            self.turn_on()