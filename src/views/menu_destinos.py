import mysql.connector

from src.dao.destinos_DAO import DestinosDAO
from src.models.destino import Destino
from src.views.menu_helpers import (
    clear_screen,
    pause,
    parse_decimal,
    read_decimal,
    read_integer,
    read_menu_action,
    show_records,
)


def menu_destinos(role):
    if role not in ("Administrador", "Agente"):
        print("Rol no autorizado.")
        return

    destinos_dao = DestinosDAO()
    if role == "Administrador":
        options = [
            ("Crear Destino", "1"),
            ("Listar Destinos", "2"),
            ("Buscar Destino por ID", "3"),
            ("Editar Destino", "4"),
            ("Eliminar Destino", "5"),
            ("Volver al Menú Principal", "6"),
        ]
    else:
        options = [
            ("Listar Destinos", "2"),
            ("Buscar Destino por ID", "3"),
            ("Volver al Menú Principal", "6"),
        ]

    while True:
        clear_screen()
        print("===========================-========================")
        print("                  Panel de Destinos                 ")
        print("===========================-========================")
        option = read_menu_action(options)
        if option is None:
            pause()
            continue

        if option == "1":
            nombre = input("Nombre: ").strip()
            descripcion = input("Descripción: ").strip()
            precio = read_decimal("Precio: ")
            if not nombre or not descripcion or precio is None:
                print("Ingrese nombre, descripción y un precio válido.")
            else:
                destino = Destino(nombre, descripcion, precio)
                destination_id = destinos_dao.create_destination(
                    destino.nombre,
                    destino.descripcion,
                    destino.precio,
                )
                print("Destino creado. ID: {}".format(destination_id))
            pause()

        elif option == "2":
            show_records(
                destinos_dao.get_all_destinations(),
                [
                    ("id", "ID"),
                    ("nombre", "Nombre"),
                    ("descripcion", "Descripción"),
                    ("precio", "Precio"),
                ],
                separator="\n",
            )
            pause()

        elif option == "3":
            destination_id = read_integer("ID del destino a buscar: ")
            if destination_id is not None:
                destino = destinos_dao.get_destination_by_id(destination_id)
                show_records(
                    [destino] if destino is not None else [],
                    [
                        ("id", "ID"),
                        ("nombre", "Nombre"),
                        ("descripcion", "Descripción"),
                        ("precio", "Precio"),
                    ],
                )
            pause()

        elif option == "4":
            destination_id = read_integer("ID del destino a editar: ")
            if destination_id is not None:
                destino = destinos_dao.get_destination_by_id(destination_id)
                if destino is None:
                    print("No se encontró ese destino.")
                else:
                    nombre = input(
                        "Nombre [{}]: ".format(destino["nombre"])
                    ).strip()
                    descripcion = input(
                        "Descripción [{}]: ".format(destino["descripcion"])
                    ).strip()
                    precio_input = input(
                        "Precio [{}] (Enter para mantenerlo): ".format(
                            destino["precio"]
                        )
                    ).strip()
                    precio = None
                    if precio_input:
                        precio = parse_decimal(precio_input)
                        if precio is None:
                            pause()
                            continue

                    updated = destinos_dao.update_destination(
                        destination_id,
                        name=nombre or None,
                        description=descripcion or None,
                        price=precio,
                    )
                    print(
                        "Destino actualizado."
                        if updated
                        else "No se realizaron cambios."
                    )
            pause()

        elif option == "5":
            destination_id = read_integer("ID del destino a eliminar: ")
            if destination_id is not None:
                try:
                    if destinos_dao.delete_destination(destination_id):
                        print("Destino eliminado.")
                    else:
                        print("No se encontró ese destino.")
                except mysql.connector.IntegrityError:
                    print("No se puede eliminar: el destino pertenece a paquetes.")
            pause()

        elif option == "6":
            return

        else:
            print("Opción no válida.")
            pause()