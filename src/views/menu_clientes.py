import mysql.connector

from src.dao.clientes_DAO import ClientesDAO
from src.models.cliente import Cliente
from src.views.menu_helpers import (
    clear_screen,
    pause,
    read_integer,
    read_menu_action,
    show_records,
)


def menu_clientes(role):
    if role not in ("Administrador", "Agente"):
        print("Rol no autorizado.")
        return

    clientes_dao = ClientesDAO()
    if role == "Administrador":
        options = [
            ("Crear Cliente", "1"),
            ("Listar Clientes", "2"),
            ("Buscar Cliente por ID", "3"),
            ("Editar Cliente", "4"),
            ("Eliminar Cliente", "5"),
            ("Volver al Menú Principal", "6"),
        ]
    else:
        options = [
            ("Listar Clientes", "2"),
            ("Buscar Cliente por ID", "3"),
            ("Volver al Menú Principal", "6"),
        ]

    while True:
        clear_screen()
        print("===========================-========================")
        print("                  Panel de Clientes                 ")
        print("===========================-========================")
        option = read_menu_action(options)
        if option is None:
            pause()
            continue

        if option == "1":
            nombre = input("Nombre: ").strip()
            correo = input("Correo: ").strip()
            telefono = input("Teléfono: ").strip()
            if not nombre or not correo or not telefono:
                print("Todos los campos son obligatorios.")
            else:
                cliente = Cliente(nombre, correo, telefono)
                try:
                    client_id = clientes_dao.create_client(
                        cliente.nombre,
                        cliente.correo,
                        cliente.telefono,
                    )
                    print("Cliente creado. ID: {}".format(client_id))
                except mysql.connector.IntegrityError:
                    print("No se pudo crear: ese correo ya está registrado.")
            pause()

        elif option == "2":
            show_records(
                clientes_dao.get_all_clients(),
                [
                    ("id", "ID"),
                    ("nombre", "Nombre"),
                    ("correo", "Correo"),
                    ("telefono", "Teléfono"),
                ],
                separator="\n",
            )
            pause()

        elif option == "3":
            client_id = read_integer("ID del cliente a buscar: ")
            if client_id is not None:
                cliente = clientes_dao.get_client_by_id(client_id)
                show_records(
                    [cliente] if cliente is not None else [],
                    [
                        ("id", "ID"),
                        ("nombre", "Nombre"),
                        ("correo", "Correo"),
                        ("telefono", "Teléfono"),
                    ],
                )
            pause()

        elif option == "4":
            client_id = read_integer("ID del cliente a editar: ")
            if client_id is not None:
                cliente = clientes_dao.get_client_by_id(client_id)
                if cliente is None:
                    print("No se encontró ese cliente.")
                else:
                    nombre = input(
                        "Nombre [{}]: ".format(cliente["nombre"])
                    ).strip()
                    correo = input(
                        "Correo [{}]: ".format(cliente["correo"])
                    ).strip()
                    telefono = input(
                        "Teléfono [{}]: ".format(cliente["telefono"])
                    ).strip()
                    try:
                        updated = clientes_dao.update_client(
                            client_id,
                            name=nombre or None,
                            email=correo or None,
                            phone=telefono or None,
                        )
                        print(
                            "Cliente actualizado."
                            if updated
                            else "No se realizaron cambios."
                        )
                    except mysql.connector.IntegrityError:
                        print("No se pudo actualizar: ese correo ya está registrado.")
            pause()

        elif option == "5":
            client_id = read_integer("ID del cliente a eliminar: ")
            if client_id is not None:
                try:
                    if clientes_dao.delete_client(client_id):
                        print("Cliente eliminado.")
                    else:
                        print("No se encontró ese cliente.")
                except mysql.connector.IntegrityError:
                    print("No se puede eliminar: el cliente tiene reservas.")
            pause()

        elif option == "6":
            return

        else:
            print("Opción no válida.")
            pause()