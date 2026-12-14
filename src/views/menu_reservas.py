from src.dao.clientes_DAO import ClientesDAO
from src.dao.paquetes_DAO import PaquetesDAO
from src.dao.reservas_DAO import ReservasDAO
from src.views.menu_helpers import (
    clear_screen,
    parse_integer,
    pause,
    read_integer,
    read_menu_action,
    show_records,
)


def menu_reservas(role):
    if role not in ("Administrador", "Agente"):
        print("Rol no autorizado.")
        return

    reservas_dao = ReservasDAO()
    clientes_dao = ClientesDAO()
    paquetes_dao = PaquetesDAO()
    if role == "Administrador":
        options = [
            ("Crear Reserva", "1"),
            ("Listar Reservas", "2"),
            ("Buscar Reserva por ID", "3"),
            ("Editar Reserva", "4"),
            ("Eliminar Reserva", "5"),
            ("Volver al Menú Principal", "6"),
        ]
    else:
        options = [
            ("Crear Reserva", "1"),
            ("Listar Reservas", "2"),
            ("Buscar Reserva por ID", "3"),
            ("Editar Reserva", "4"),
            ("Volver al Menú Principal", "6"),
        ]

    while True:
        clear_screen()
        print("===========================-========================")
        print("                  Panel de Reservas                 ")
        print("===========================-========================")
        option = read_menu_action(options)
        if option is None:
            pause()
            continue

        if option == "1":
            print("\nClientes disponibles:")
            show_records(
                clientes_dao.get_all_clients(),
                [("id", "ID"), ("nombre", "Nombre")],
            )
            client_id = read_integer("ID del cliente: ")

            print("\nPaquetes disponibles:")
            show_records(
                paquetes_dao.get_all_packages(),
                [("id", "ID"), ("nombre", "Nombre")],
            )
            package_id = read_integer("ID del paquete: ")

            if client_id is None or package_id is None:
                pause()
                continue
            if clientes_dao.get_client_by_id(client_id) is None:
                print("No existe ese cliente.")
            elif paquetes_dao.get_package_by_id(package_id) is None:
                print("No existe ese paquete.")
            else:
                reservation_id = reservas_dao.create_reservation(
                    client_id,
                    package_id,
                )
                print("Reserva creada. ID: {}".format(reservation_id))
            pause()

        elif option == "2":
            show_records(
                reservas_dao.get_all_reservations(),
                [
                    ("id", "ID"),
                    ("cliente_nombre", "Cliente"),
                    ("paquete_nombre", "Paquete"),
                    ("fecha_reserva", "Fecha"),
                ],
            )
            pause()

        elif option == "3":
            reservation_id = read_integer("ID de la reserva a buscar: ")
            if reservation_id is not None:
                reservation = reservas_dao.get_reservation_by_id(
                    reservation_id
                )
                show_records(
                    [reservation] if reservation is not None else [],
                    [
                        ("id", "ID"),
                        ("cliente_id", "ID cliente"),
                        ("paquete_id", "ID paquete"),
                        ("fecha_reserva", "Fecha"),
                    ],
                    separator="\n",
                )
            pause()

        elif option == "4":
            reservation_id = read_integer("ID de la reserva a editar: ")
            if reservation_id is not None:
                reservation = reservas_dao.get_reservation_by_id(
                    reservation_id
                )
                if reservation is None:
                    print("No se encontró esa reserva.")
                else:
                    print("\nClientes disponibles:")
                    show_records(
                        clientes_dao.get_all_clients(),
                        [("id", "ID"), ("nombre", "Nombre")],
                    )
                    client_text = input(
                        "Nuevo ID de cliente [{}] (Enter conserva): ".format(
                            reservation["cliente_id"]
                        )
                    ).strip()
                    client_id = parse_integer(client_text) if client_text else None
                    print("\nPaquetes disponibles:")
                    show_records(
                        paquetes_dao.get_all_packages(),
                        [("id", "ID"), ("nombre", "Nombre")],
                    )
                    package_text = input(
                        "Nuevo ID de paquete [{}] (Enter conserva): ".format(
                            reservation["paquete_id"]
                        )
                    ).strip()
                    package_id = parse_integer(package_text) if package_text else None

                    if client_text and client_id is None:
                        pause()
                        continue
                    if package_text and package_id is None:
                        pause()
                        continue
                    if (
                        client_id is not None
                        and clientes_dao.get_client_by_id(client_id) is None
                    ):
                        print("No existe ese cliente.")
                    elif (
                        package_id is not None
                        and paquetes_dao.get_package_by_id(package_id) is None
                    ):
                        print("No existe ese paquete.")
                    else:
                        updated = reservas_dao.update_reservation(
                            reservation_id,
                            client_id=client_id,
                            package_id=package_id,
                        )
                        print(
                            "Reserva actualizada."
                            if updated
                            else "No se realizaron cambios."
                        )
            pause()

        elif option == "5":
            reservation_id = read_integer("ID de la reserva a eliminar: ")
            if reservation_id is not None:
                if reservas_dao.delete_reservation(reservation_id):
                    print("Reserva eliminada.")
                else:
                    print("No se encontró esa reserva.")
            pause()

        elif option == "6":
            return

        else:
            print("Opción no válida.")
            pause()