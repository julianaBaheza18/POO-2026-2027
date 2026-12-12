# PROGRAMA: REGISTRO DE MASCOTAS
# PROGRAMACION TRADICIONAL
# ASIGNATURA: PROGRAMACION ORIENTADA A OBJETOS

# Funcion para registrar los datos de la mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    return nombre, especie, edad


# Funcion para mostrar la informacion de la mascota
def mostrar_mascota(nombre, especie, edad):
    print("\n===== INFORMACION DE LA MASCOTA =====")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Programa principal
print("================================")
print("   SISTEMA DE REGISTRO DE MASCOTAS")
print("================================")

# Registrar una mascota
nombre, especie, edad = registrar_mascota()

# Mostrar los datos registrados
mostrar_mascota(nombre, especie, edad)

# Pausa para salir del programa
input("\nPresiona ENTER para salir...")
