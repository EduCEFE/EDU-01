from .assistant import Assistant

def main(): 
    liz = Assistant("LIZ")
    command = "encender luz"
    parts = command.split()
    print(parts)
    print(parts[0])
    print(parts[1])
    print("================================")
    print("          LIZ")
    print("   Personal AI Assistant")
    print("================================")
    print()
    print("LIZ: Hola Eduardo. Estoy lista.")

    while True:
        command = input("Tú: ").lower().strip()

        response = liz.respond_to_command(command)

        print(f"{liz.name}: {response}")

        if command == "salir":
            break

if __name__ == "__main__":
    main()