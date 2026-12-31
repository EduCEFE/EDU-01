from flux_led import WifiLedBulb


def main():

    ip = input("IP del switch: ").strip()

    switch = WifiLedBulb(ip)

    switch.refreshState()

    print("Información del dispositivo:")
    print(switch)

    print("Estado actual:", switch.isOn())


if __name__ == "__main__":
    main()