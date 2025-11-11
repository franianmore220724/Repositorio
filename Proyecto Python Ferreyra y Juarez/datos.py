# Datos.py
import json
import os


archivo_datos = "datos.txt"

# Si el archivo existe, cargamos los datos anteriores
if os.path.exists(archivo_datos):
    with open(archivo_datos, "r", encoding="utf-8") as archivo:
        try:
            registros = json.load(archivo)
        except json.JSONDecodeError:
            registros = []
else:
    registros = []

# Bucle para ingresar varios estudiantes
while True:
    nombre = input("Ingresa el nombre: ")
    apellido = input("Ingresa el apellido: ")
    Fechadenacimiento = input("Ingresa fecha de nacimiento: ")
    DNI = input("Ingrese dni: ")
    Telefono = input("Ingresa telefono: ")
    Deporte = input("Ingresa deporte: ")

    # Guardar en lista de registros
    registros.append({"nombre": nombre, "apellido": apellido})

    # Preguntar si desea continuar
    continuar = input("¿Quieres ingresar otro estudiante? (s/n): ").strip().lower()
    if continuar != "s":
        break

# Mostrar todos los registros en pantalla
print("\nRegistros actuales:")
for r in registros:
    print(f"- {r['nombre']} {r['apellido']}")

# Guardar todo en el archivo JSON
with open(archivo_datos, "w", encoding="utf-8") as archivo:
    json.dump(registros, archivo, ensure_ascii=False, indent=4)

print(f"\nTodos los datos se han guardado en '{archivo_datos}'.")