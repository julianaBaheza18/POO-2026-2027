# Clase que representa a un cliente del restaurante
class Cliente:

    # Constructor de la clase
    def __init__(self, nombre, identificacion, telefono):
        self.nombre = nombre
        self.identificacion = identificacion
        self.telefono = telefono

    # Método para mostrar la información del cliente
    def __str__(self):
        return (f"Cliente: {self.nombre} | "
                f"Identificación: {self.identificacion} | "
                f"Teléfono: {self.telefono}")
