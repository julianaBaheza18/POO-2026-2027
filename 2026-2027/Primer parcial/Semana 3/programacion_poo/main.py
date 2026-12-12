
# PROGRAMA PRINCIPAL: REGISTRO DE MASCOTAS
# PROGRAMACION ORIENTADA A OBJETOS

# Importar la clase Mascota
from mascota import Mascota

print("================================")
print("   SISTEMA DE REGISTRO DE MASCOTAS")
print("================================")

# Crear dos objetos de la clase Mascota
mascota1 = Mascota("Luna", "Perro", 3)
mascota2 = Mascota("Michi", "Gato", 2)

# Mostrar informacion de la primera mascota
print("\n----- MASCOTA 1 -----")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

# Mostrar informacion de la segunda mascota
print("\n----- MASCOTA 2 -----")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()

# Pausa para salir del programa
input("\nPresiona ENTER para salir...")
