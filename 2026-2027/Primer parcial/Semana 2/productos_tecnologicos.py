# Programa: Tienda de productos tecnologicos
# Asignatura: Programacion Orientada a Objetos

class ProductoTecnologico:


    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    
    def mostrar_informacion(self):
        print("Nombre del producto:", self.nombre)
        print("Precio: $", self.precio)
        print("Stock disponible:", self.stock)

   
    def vender(self, cantidad):
        if cantidad > 0 and cantidad <= self.stock:
            self.stock = self.stock - cantidad
            print("Venta realizada correctamente.")
            print("Cantidad vendida:", cantidad)
            print("Stock restante:", self.stock)
        else:
            print("No hay suficiente stock disponible.")



producto1 = ProductoTecnologico("Laptop HP", 650.00, 5)
producto2 = ProductoTecnologico("Celular Samsung", 350.00, 10)
producto3 = ProductoTecnologico("Audifonos Bluetooth", 25.00, 15)


print("===== TIENDA DE PRODUCTOS TECNOLOGICOS =====")

print("\n--- PRODUCTO 1 ---")
producto1.mostrar_informacion()

print("\n--- PRODUCTO 2 ---")
producto2.mostrar_informacion()

print("\n--- PRODUCTO 3 ---")
producto3.mostrar_informacion()


print("\n===== REGISTRO DE VENTA =====")
producto1.vender(2)


print("\n===== STOCK ACTUALIZADO =====")
producto1.mostrar_informacion()

input("\nPresiona ENTER para salir...")
