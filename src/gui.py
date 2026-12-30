import sys
from PySide6.QtCore import QTimer, QThread, Signal, Slot

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit
)

from .assistant import Assistant
from .device_loader import load_devices
from .device_worker import DeviceWorker
from pathlib import Path
from PySide6.QtGui import QShortcut, QKeySequence


class LizWindow(QMainWindow):

    command_requested = Signal(str)
    refresh_requested = Signal()

    def __init__(self):
        super().__init__()

        self.liz = Assistant("LIZ")

        self.liz.devices = load_devices()

        self.device_labels = {}

        self.setWindowTitle("EDU-01 | LIZ")
        self.resize(700, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()

        self.title = QLabel("LIZ - Personal Assistant")
        self.title.setObjectName("title")

        self.response = QLabel("Hola Eduardo. Estoy lista.")
        self.response.setObjectName("response")
        self.response.setWordWrap(True)

        layout.addWidget(self.title)
        layout.addWidget(self.response)

        # Controles de dispositivos
        for device in self.liz.devices:
            device_layout = QHBoxLayout()

            label = QLabel(f"{device}: apagado")
            self.device_labels[device] = label

            on_button = QPushButton("Encender")
            off_button = QPushButton("Apagar")

            on_button.setObjectName("onButton")
            off_button.setObjectName("offButton")

            on_button.clicked.connect(
                lambda checked=False, d=device:
                self.execute_command(f"encender {d}")
            )

            off_button.clicked.connect(
                lambda checked=False, d=device:
                self.execute_command(f"apagar {d}")
            )

            device_layout.addWidget(label)
            device_layout.addWidget(on_button)
            device_layout.addWidget(off_button)

            layout.addLayout(device_layout)

        # 
        layout.addWidget(QLabel("Control por grupos"))

        groups = list(self.liz.get_groups().keys())
        groups.append("todo")

        for group in groups:

            group_layout = QHBoxLayout()

            group_label = QLabel(group.capitalize())

            on_button = QPushButton("Encender")
            off_button = QPushButton("Apagar")

            on_button.setObjectName("onButton")
            off_button.setObjectName("offButton")

            on_button.clicked.connect(
                lambda checked=False, g=group:
                self.execute_command(f"encender {g}")
            )

            off_button.clicked.connect(
                lambda checked=False, g=group:
                self.execute_command(f"apagar {g}")
            )

            group_layout.addWidget(group_label)
            group_layout.addWidget(on_button)
            group_layout.addWidget(off_button)

            layout.addLayout(group_layout)

        # Botón de consulta
        status_button = QPushButton("Consultar estado")
        status_button.clicked.connect(self.show_status)

        layout.addWidget(status_button)

        # Entrada de comandos
        command_layout = QHBoxLayout()

        self.command_input = QLineEdit()
        self.command_input.setPlaceholderText(
            "Escribe un comando..."
        )

        send_button = QPushButton("Enviar")

        send_button.clicked.connect(self.send_command)
        self.command_input.returnPressed.connect(
            self.send_command
        )

        command_layout.addWidget(self.command_input)
        command_layout.addWidget(send_button)

        layout.addLayout(command_layout)

        central_widget.setLayout(layout)

        self.update_devices()
        self.busy = False
        self.closing = False

        self.update_devices()

        # Crear el hilo secundario
        self.worker_thread = QThread(self)

        # Crear el objeto Worker
        self.worker = DeviceWorker(self.liz)

        # Mover el Worker al hilo secundario
        self.worker.moveToThread(self.worker_thread)

        # Conectar solicitudes
        self.command_requested.connect(
            self.worker.execute_command
        )

        self.refresh_requested.connect(
            self.worker.refresh_devices
        )

        # Conectar respuestas
        self.worker.command_finished.connect(
            self.on_command_finished
        )

        self.worker.refresh_finished.connect(
            self.on_refresh_finished
        )

        self.worker.error_occurred.connect(
            self.on_worker_error
        )

        self.worker_thread.finished.connect(
            self.worker.deleteLater
        )

        # Iniciar el hilo
        self.worker_thread.start()

        # Configurar sincronización periódica
        self.refresh_timer = QTimer(self)

        self.refresh_timer.timeout.connect(
            self.refresh_all_devices
        )

        self.refresh_timer.start(5000)

        self.fullscreen_shortcut = QShortcut(
            QKeySequence("F11"), self
        )

        self.fullscreen_shortcut.activated.connect(
            self.toggle_fullscreen
        )

        self.escape_shortcut = QShortcut(
            QKeySequence("Escape"), self
        )

        self.escape_shortcut.activated.connect(
            self.showNormal
        )
        

    def show_status(self):
        self.execute_command("estado")

    def execute_command(self, command):

        if self.busy or self.closing:
            self.response.setText(
                "Estoy procesando otra operación."
            )
            return

        self.busy = True

        self.response.setText("Procesando comando...")

        self.command_requested.emit(command)
        

    def update_devices(self, states=None):

        if states is None:

            states = {
                name: device.state
                for name, device in self.liz.devices.items()
            }

        for name, state in states.items():

            label = self.device_labels[name]

            label.setText(f"{name}: {state}")

            if state == "encendido":
                color = "#22c55e"

            elif state == "apagado":
                color = "#94a3b8"

            else:
                color = "#ef4444"

            label.setStyleSheet(
                f"color: {color}; font-weight: bold;"
            )

    def send_command(self):
        command = self.command_input.text().strip().lower()

        if command == "salir":
            self.close()
            return

        self.execute_command(command)
        self.command_input.clear()

    def refresh_all_devices(self):

        if self.busy or self.closing:
            return

        self.busy = True

        self.refresh_requested.emit()

    @Slot(str, dict)
    def on_command_finished(self, response, states):

        self.response.setText(response)

        self.update_devices(states)

        self.busy = False

    @Slot(dict)
    def on_refresh_finished(self, states):

        self.update_devices(states)

        self.busy = False

    @Slot(str)
    def on_worker_error(self, error):

        self.response.setText(f"Error: {error}")

        self.busy = False
        

    def closeEvent(self, event):

        self.closing = True

        self.refresh_timer.stop()

        self.worker_thread.quit()

        if self.worker_thread.wait(5000):
            event.accept()

        else:
            self.response.setText(
                "Esperando a que termine la comunicación..."
            )

            event.ignore()

    def toggle_fullscreen(self):

        if self.isFullScreen():
            self.showNormal()
        else:
            self.showFullScreen()


def main():

    app = QApplication(sys.argv)

    theme_path = (
        Path(__file__).resolve().parent
        / "resources"
        / "theme.qss"
    )

    if theme_path.exists():
        app.setStyleSheet(
            theme_path.read_text(encoding="utf-8")
        )

    window = LizWindow()

    if "--fullscreen" in sys.argv:
        window.showFullScreen()
    else:
        window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()