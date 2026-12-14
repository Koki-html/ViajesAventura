from src.dao.historial_DAO import HistorialDAO
from src.views.menu_helpers import (
    clear_screen,
    pause,
    read_integer,
    read_menu_action,
    show_records,
)


def menu_historial(role):
    if role not in ("Administrador", "Agente"):
        print("Rol no autorizado.")
        return

    historial_dao = HistorialDAO()
    options = [
        ("Ver Historial de Acceso", "1"),
        ("Buscar Acceso por ID", "2"),
        ("Volver al Menú Principal", "3"),
    ]

    while True:
        clear_screen()
        print("===========================-========================")
        print("                  Panel de Historial                ")
        print("===========================-========================")
        option = read_menu_action(options)
        if option is None:
            pause()
            continue

        if option == "1":
            show_records(
                historial_dao.get_all_accesses(),
                [
                    ("id", "ID"),
                    ("nombre", "Usuario"),
                    ("correo", "Correo"),
                    ("fecha_acceso", "Fecha de acceso"),
                ],
                separator="\n",
            )
            pause()
        elif option == "2":
            access_id = read_integer("ID del acceso a buscar: ")
            if access_id is not None:
                access = historial_dao.get_access_by_id(access_id)
                show_records(
                    [access] if access is not None else [],
                    [
                        ("id", "ID"),
                        ("nombre", "Usuario"),
                        ("correo", "Correo"),
                        ("fecha_acceso", "Fecha de acceso"),
                    ],
                    separator="\n",
                )
            pause()
        elif option == "3":
            return
        else:
            print("Opción no válida.")
            pause()