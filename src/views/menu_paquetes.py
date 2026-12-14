import mysql.connector
import requests

from src.dao.destinos_DAO import DestinosDAO
from src.dao.paquetes_DAO import PaquetesDAO
from src.dao.paquetes_destinos_DAO import PaquetesDestinosDAO
from src.models.paquete import Paquete
from src.views.menu_helpers import (
    clear_screen,
    parse_decimal,
    parse_id_list,
    pause,
    read_decimal,
    read_integer,
    read_menu_action,
    show_records,
)


def menu_paquetes(role):
    if role not in ("Administrador", "Agente"):
        print("Rol no autorizado.")
        return

    paquetes_dao = PaquetesDAO()
    destinos_dao = DestinosDAO()
    relaciones_dao = PaquetesDestinosDAO()
    if role == "Administrador":
        options = [
            ("Crear Paquete", "1"),
            ("Listar Paquetes", "2"),
            ("Buscar Paquete por ID", "3"),
            ("Editar Paquete", "4"),
            ("Eliminar Paquete", "5"),
            ("Volver al Menú Principal", "6"),
        ]
    else:
        options = [
            ("Listar Paquetes", "2"),
            ("Buscar Paquete por ID", "3"),
            ("Volver al Menú Principal", "6"),
        ]

    while True:
        clear_screen()
        print("===========================-========================")
        print("                  Panel de Paquetes                 ")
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
                pause()
                continue

            print("\nDestinos disponibles:")
            show_records(
                destinos_dao.get_all_destinations(),
                [("id", "ID"), ("nombre", "Nombre")],
            )
            destination_ids = parse_id_list(
                input("IDs de destinos separados por coma (Enter = ninguno): ")
            )
            if destination_ids is None:
                pause()
                continue
            if any(
                destinos_dao.get_destination_by_id(destination_id) is None
                for destination_id in destination_ids
            ):
                print("Uno o más destinos no existen.")
                pause()
                continue

            paquete = Paquete(nombre, descripcion, precio)
            package_id = paquetes_dao.create_package(
                paquete.nombre,
                paquete.descripcion,
                paquete.precio,
            )
            relaciones_dao.replace_destinations_for_package(
                package_id,
                destination_ids,
            )
            print("Paquete creado. ID: {}".format(package_id))
            pause()

        elif option == "2":
            packages = paquetes_dao.get_all_packages()
            if not packages:
                print("No hay paquetes.")
            for package in packages:
                destinations = relaciones_dao.get_destinations_for_package(
                    package["id"]
                )
                destination_names = ", ".join(
                    destination["nombre"] for destination in destinations
                )
                print(
                    "ID: {} | Nombre: {} | Descripción: {} | Precio: {} "
                    "| Destinos: {}".format(
                        package["id"],
                        package["nombre"],
                        package["descripcion"],
                        package["precio"],
                        destination_names or "Ninguno",
                    )
                )
            pause()

        elif option == "3":
            package_id = read_integer("ID del paquete a buscar: ")
            if package_id is not None:
                package = paquetes_dao.get_package_by_id(package_id)
                if package is None:
                    print("No se encontró ese paquete.")
                else:
                    destinations = relaciones_dao.get_destinations_for_package(
                        package_id
                    )
                    try:
                        price_usd = requests.get(
                            "https://api.exchangerate.host/convert",
                            params={
                                "from": "CLP",
                                "to": "USD",
                                "amount": package["precio"],
                            },
                        ).json()["result"]
                    except Exception as e:
                        print("Error al obtener el tipo de cambio: {}".format(e))
                        price_usd = "No disponible"
                    destination_names = ", ".join(
                        destination["nombre"] for destination in destinations
                    )
                    print(
                        "ID: {}\nNombre: {}\nDescripción: {}\nPrecio: {}"
                        "\nPrecio (USD): {}\nDestinos: {}".format(
                            package["id"],
                            package["nombre"],
                            package["descripcion"],
                            package["precio"],
                            price_usd,
                            destination_names or "Ninguno",
                        )
                    )
            pause()

        elif option == "4":
            package_id = read_integer("ID del paquete a editar: ")
            if package_id is None:
                pause()
                continue
            package = paquetes_dao.get_package_by_id(package_id)
            if package is None:
                print("No se encontró ese paquete.")
                pause()
                continue

            nombre = input(
                "Nombre [{}]: ".format(package["nombre"])
            ).strip()
            descripcion = input(
                "Descripción [{}]: ".format(package["descripcion"])
            ).strip()
            price_text = input(
                "Precio [{}] (Enter para mantenerlo): ".format(
                    package["precio"]
                )
            ).strip()
            price = parse_decimal(price_text) if price_text else None
            if price_text and price is None:
                pause()
                continue

            current_destinations = (
                relaciones_dao.get_destinations_for_package(package_id)
            )
            current_ids = ", ".join(
                str(destination["id"]) for destination in current_destinations
            )
            print("\nDestinos disponibles:")
            show_records(
                destinos_dao.get_all_destinations(),
                [("id", "ID"), ("nombre", "Nombre")],
            )
            destination_text = input(
                "Nuevos IDs [{}] (Enter conserva, 'ninguno' quita todos): "
                .format(current_ids or "ninguno")
            ).strip()
            destination_ids = None
            if destination_text:
                destination_ids = parse_id_list(destination_text)
                if destination_ids is None:
                    pause()
                    continue
                if any(
                    destinos_dao.get_destination_by_id(destination_id) is None
                    for destination_id in destination_ids
                ):
                    print("Uno o más destinos no existen.")
                    pause()
                    continue

            updated = paquetes_dao.update_package(
                package_id,
                name=nombre or None,
                description=descripcion or None,
                price=price,
            )
            if destination_ids is not None:
                relaciones_dao.replace_destinations_for_package(
                    package_id,
                    destination_ids,
                )
            print(
                "Paquete actualizado."
                if updated or destination_ids is not None
                else "No se realizaron cambios."
            )
            pause()

        elif option == "5":
            package_id = read_integer("ID del paquete a eliminar: ")
            if package_id is not None:
                try:
                    deleted = paquetes_dao.delete_package(package_id)
                    print(
                        "Paquete eliminado."
                        if deleted
                        else "No se encontró ese paquete."
                    )
                except mysql.connector.IntegrityError:
                    print(
                        "No se puede eliminar: el paquete tiene reservas "
                        "asociadas."
                    )
            pause()

        elif option == "6":
            return

        else:
            print("Opción no válida.")
            pause()
