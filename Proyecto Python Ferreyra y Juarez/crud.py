import json
import os

# Nombre del archivo donde guardaremos los datos
ARCHIVO = "crud.txt"

# Lista que almacenará los socios en memoria
socios = []


def cargar_datos():
    """Carga los datos desde el archivo JSON si existe."""
    global socios
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            try:
                socios = json.load(f)
            except json.JSONDecodeError:
                socios = []


def guardar_datos():
    """Guarda los datos en el archivo en formato JSON."""
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(socios, f, indent=4, ensure_ascii=False)


def mostrar_menu():
    print("\n--- MENÚ DE SOCIOS ---")
    print("1. Agregar socio")
    print("2. Mostrar socios")
    print("3. Buscar socio por número")
    print("4. Modificar socio")
    print("5. Eliminar socio")
    print("6. Salir")


def agregar_socio():
    numero = input("Ingrese número de socio: ")
    dni = input("Ingrese DNI: ")
    apellido = input("Ingrese apellido: ")
    nombre = input("Ingrese nombre: ")
    telefono = input("Ingrese teléfono: ")

    socio = {
        "numero": numero,
        "dni": dni,
        "apellido": apellido,
        "nombre": nombre,
        "telefono": telefono
    }
    socios.append(socio)
    guardar_datos()
    print("✅ Socio agregado con éxito.")


def mostrar_socios():
    if not socios:
        print("No hay socios registrados.")
        return
    for socio in socios:
        print(f"{socio['numero']} - {socio['dni']} - {socio['apellido']}, {socio['nombre']} - {socio['telefono']}")


def buscar_socio():
    numero = input("Ingrese el número de socio a buscar: ")
    for socio in socios:
        if socio["numero"] == numero:
            print(f"Socio encontrado: {socio}")
            return socio
    print("❌ No se encontró el socio.")
    return None


def modificar_socio():
    socio = buscar_socio()
    if socio:
        print("Ingrese nuevos datos (deje en blanco para mantener el valor actual):")
        dni = input(f"DNI ({socio['dni']}): ") or socio['dni']
        apellido = input(f"Apellido ({socio['apellido']}): ") or socio['apellido']
        nombre = input(f"Nombre ({socio['nombre']}): ") or socio['nombre']
        telefono = input(f"Teléfono ({socio['telefono']}): ") or socio['telefono']

        socio.update({"dni": dni, "apellido": apellido, "nombre": nombre, "telefono": telefono})
        guardar_datos()
        print("✅ Socio actualizado.")


def eliminar_socio():
    socio = buscar_socio()
    if socio:
        socios.remove(socio)
        guardar_datos()
        print("✅ Socio eliminado.")


# Programa principal
cargar_datos()  # Cargamos datos al iniciar

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_socio()
    elif opcion == "2":
        mostrar_socios()
    elif opcion == "3":
        buscar_socio()
    elif opcion == "4":
        modificar_socio()
    elif opcion == "5":
        eliminar_socio()
    elif opcion == "6":
        print("👋 Saliendo del programa...")
        break
    else:
        print("❌ Opción inválida, intente de nuevo.")