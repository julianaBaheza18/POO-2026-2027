# Importamos las clases Producto y Cliente
from modelos.producto import Producto
from modelos.cliente import Cliente


# Clase que administra el restaurante
class Restaurante:

    # Constructor de la clase
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Método para registrar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Método para registrar clientes
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Método para mostrar los productos
    def mostrar_productos(self):
        print("\n--- PRODUCTOS DEL RESTAURANTE ---")
        for producto in self.productos:
            print(producto)

    # Método para mostrar los clientes
    def mostrar_clientes(self):
        print("\n--- CLIENTES REGISTRADOS ---")
        for cliente in self.clientes:
            print(cliente)

    # Método para mostrar el restaurante
    def __str__(self):
        return f"Restaurante: {self.nombre}"
