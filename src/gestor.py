"""
Gestión CRUD de clientes.
"""

import json
import os
import re

from cliente import Cliente

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class GestorClientes:

    def __init__(self, archivo = os.path.join(BASE_DIR, "data", "clientes.json")):
        self.archivo = archivo

        if not os.path.exists(self.archivo):
            with open(self.archivo, "w", encoding="utf-8") as f:
                json.dump([], f)

    def cargar_clientes(self):
        with open(self.archivo, "r", encoding="utf-8") as f:
            return json.load(f)

    def guardar_clientes(self, clientes):
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump(clientes, f, indent=4)

    def validar_email(self, correo):
        patron = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
        return re.match(patron, correo)

    def validar_telefono(self, telefono):
        return telefono.isdigit() and len(telefono) == 10

    def crear_cliente(self, cliente):
        clientes = self.cargar_clientes()

        clientes.append(cliente.to_dict())

        self.guardar_clientes(clientes)

    def listar_clientes(self):
        return self.cargar_clientes()

    def buscar_cliente(self, id_cliente):
        clientes = self.cargar_clientes()

        for cliente in clientes:
            if cliente["id_cliente"] == id_cliente:
                return cliente

        return None

    def actualizar_cliente(
        self,
        id_cliente,
        correo,
        telefono,
        direccion
    ):
        clientes = self.cargar_clientes()

        for cliente in clientes:
            if cliente["id_cliente"] == id_cliente:
                cliente["correo"] = correo
                cliente["telefono"] = telefono
                cliente["direccion"] = direccion

        self.guardar_clientes(clientes)

    def eliminar_cliente(self, id_cliente):
        clientes = self.cargar_clientes()

        clientes = [
            c for c in clientes
            if c["id_cliente"] != id_cliente
        ]

        self.guardar_clientes(clientes)