from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

restaurante = Restaurante("Sabor Casero")

producto1 = Producto("Hamburguesa", 3.50, "Comida")
producto2 = Producto("Pizza", 5.00, "Comida")
producto3 = Producto("Jugo natural", 1.50, "Bebida")

cliente1 = Cliente("María López", "1723456789", "0991234567")
cliente2 = Cliente("Carlos Pérez", "1723456780", "0987654321")

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

print("================================")
print(restaurante)
print("================================")

restaurante.mostrar_productos()
restaurante.mostrar_clientes()

input("\nPresione ENTER para salir...")
