import time

from flux_led import WifiLedBulb


def main():

    ip = input("IP del switch: ").strip()

    switch = WifiLedBulb(ip)

    switch.refreshState()

    initial_state = switch.isOn()

    print("Estado inicial:", initial_state)

    confirmation = input(
        "¿Confirmas que es el switch del cargador? (s/n): "
    )

    if confirmation.lower().strip() != "s":
        print("Prueba cancelada.")
        return

    try:

        print("\nApagando switch...")

        switch.turnOff()

        time.sleep(2)

        switch.refreshState()

        print("Estado actual:", switch.isOn())

        print("\nEncendiendo switch...")

        switch.turnOn()

        time.sleep(2)

        switch.refreshState()

        print("Estado actual:", switch.isOn())

    finally:

        print("\nRestaurando estado original...")

        if initial_state:
            switch.turnOn()
        else:
            switch.turnOff()

        time.sleep(1)

        switch.refreshState()

        print("Estado final:", switch.isOn())


if __name__ == "__main__":
    main()