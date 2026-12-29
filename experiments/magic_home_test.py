import time

from flux_led import WifiLedBulb


bulb = WifiLedBulb("192.168.31.48")

bulb.refreshState()

initial_state = bulb.isOn()

print(f"Estado inicial: {initial_state}")

try:
    print("Apagando foco...")
    bulb.turnOff()

    time.sleep(3)

    print("Encendiendo foco...")
    bulb.turnOn()

    time.sleep(3)

finally:
    print("Restaurando estado original...")

    if initial_state:
        bulb.turnOn()
    else:
        bulb.turnOff()

bulb.refreshState()

print(f"Estado final: {bulb.isOn()}")