"""
Módulo que define la clase Cliente.
"""


class Cliente:
    """
    Representa un cliente del sistema AXANET.
    """

    def __init__(
        self,
        id_cliente,
        nombre,
        correo,
        telefono,
        direccion
    ):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono
        self.direccion = direccion

    def to_dict(self):
        """
        Convierte el objeto Cliente en diccionario.
        """
        return {
            "id_cliente": self.id_cliente,
            "nombre": self.nombre,
            "correo": self.correo,
            "telefono": self.telefono,
            "direccion": self.direccion
        }