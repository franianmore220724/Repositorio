def saludo():
    print("=== Saludo en Python ===")
    print("Saludos disponibles:")
    print("1. Buen día! ")
    print("2. Buenas tardes!")
    print("3. Buenas noches!")
    print("4. Salir")

    while True:
        opcion = input("\nElige un saludo (1-4): ")

        if opcion == "4":
            print("Hasta luego")
            break

        if opcion not in ["1", "2", "3", "4"]:
            print("Opción inválida. Intenta de nuevo.")
            continue

        try:
            num1 = float(input("Buen día! "))
            num2 = float(input("Buenas tardes! "))
            num3 = float(input("Buenas noches! "))
            num4 = float(input("Salir "))

        except ValueError:
            print("Por favor ingresa números válidos.")
            continue

if __name__ == "__main__":
    saludo()
