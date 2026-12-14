from src.views.menu_clientes import menu_clientes
from src.views.menu_destinos import menu_destinos
from src.views.menu_historial import menu_historial
from src.views.menu_paquetes import menu_paquetes
from src.views.menu_reservas import menu_reservas
from src.views.menu_usuarios import menu_usuarios
from src.views.menu_helpers import clear_screen, pause, read_menu_action


def Menu(user):
    if user not in ("Administrador", "Agente"):
        print("Rol no autorizado.")
        return

    while True:
        clear_screen()
        print("===========================-========================")
        print("                  Menú Principal                   ")
        print("===========================-========================")

        options = [
            ("Panel de Destinos", "destino"),
            ("Panel de Paquetes", "paquete"),
            ("Panel de Clientes", "cliente"),
            ("Panel de Reservas", "reserva"),
            ("Panel de Usuarios", "usuarios"),
            ("Revisar Historial de Acceso", "historial"),
            ("Cerrar Sesión", "logout"),
        ]
        action = read_menu_action(options)
        if action is None:
            pause()
            continue

        if action == "usuarios":
            menu_usuarios(user)
        elif action == "destino":
            menu_destinos(user)
        elif action == "paquete":
            menu_paquetes(user)
        elif action == "cliente":
            menu_clientes(user)
        elif action == "reserva":
            menu_reservas(user)
        elif action == "historial":
            menu_historial(user)
        elif action == "logout":
            print("Cerrando sesión...")
            return