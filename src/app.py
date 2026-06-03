from cliente import Cliente
from gestor import GestorClientes

gestor = GestorClientes()


def crear_cliente():

    id_cliente = input("ID: ")
    nombre = input("Nombre: ")

    while True:
        correo = input("Correo: ")
        if gestor.validar_email(correo):
            break
        print("Correo inválido.")

    while True:
        telefono = input("Teléfono (10 dígitos): ")
        if gestor.validar_telefono(telefono):
            break
        print("Teléfono inválido.")

    direccion = input("Dirección: ")

    cliente = Cliente(
        id_cliente,
        nombre,
        correo,
        telefono,
        direccion
    )

    gestor.crear_cliente(cliente)

    print("Cliente creado correctamente.")


def listar_clientes():

    clientes = gestor.listar_clientes()

    if not clientes:
        print("No existen clientes.")
        return

    for cliente in clientes:
        print(cliente)


def buscar_cliente():

    id_cliente = input("ID del cliente: ")

    cliente = gestor.buscar_cliente(id_cliente)

    if cliente:
        print(cliente)
    else:
        print("Cliente no encontrado.")


def actualizar_cliente():

    id_cliente = input("ID del cliente: ")

    correo = input("Nuevo correo: ")
    telefono = input("Nuevo teléfono: ")
    direccion = input("Nueva dirección: ")

    gestor.actualizar_cliente(
        id_cliente,
        correo,
        telefono,
        direccion
    )

    print("Cliente actualizado.")


def eliminar_cliente():

    id_cliente = input("ID del cliente: ")

    gestor.eliminar_cliente(id_cliente)

    print("Cliente eliminado.")


while True:

    print("\n===== AXANET =====")
    print("1. Crear")
    print("2. Listar")
    print("3. Buscar")
    print("4. Actualizar")
    print("5. Eliminar")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        crear_cliente()

    elif opcion == "2":
        listar_clientes()

    elif opcion == "3":
        buscar_cliente()

    elif opcion == "4":
        actualizar_cliente()

    elif opcion == "5":
        eliminar_cliente()

    elif opcion == "6":
        break

    else:
        print("Opción inválida.")