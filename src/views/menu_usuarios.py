import mysql.connector

from src.controllers.authcontroller import Register, UpdateUser
from src.dao.usuarios_DAO import UsuariosDAO
from src.models.usuario import Usuario
from src.views.menu_helpers import (
    clear_screen,
    pause,
    read_integer,
    read_menu_action,
    show_records,
)


def menu_usuarios(role):
    if role not in ("Administrador", "Agente"):
        print("Rol no autorizado.")
        return

    usuarios_dao = UsuariosDAO()
    if role == "Administrador":
        options = [
            ("Crear Usuario", "1"),
            ("Listar Usuarios", "2"),
            ("Buscar Usuario por ID", "3"),
            ("Editar Usuario", "4"),
            ("Eliminar Usuario", "5"),
            ("Volver al Menú Principal", "6"),
        ]
    else:
        options = [
            ("Listar Usuarios", "2"),
            ("Buscar Usuario por ID", "3"),
            ("Volver al Menú Principal", "6"),
        ]

    while True:
        clear_screen()
        print("===========================-========================")
        print("                  Panel de Usuarios                 ")
        print("===========================-========================")
        option = read_menu_action(options)
        if option is None:
            pause()
            continue

        if option == "1":
            nombre = input("Nombre: ").strip()
            correo = input("Correo: ").strip()
            password = input("Contraseña: ")
            rol = input("Rol (Agente/Administrador) [Agente]: ").strip()
            rol = rol or "Agente"

            if not nombre or not correo or not password:
                print("Todos los campos son obligatorios.")
            elif rol not in ("Agente", "Administrador"):
                print("El rol debe ser Agente o Administrador.")
            else:
                usuario = Usuario(nombre, password, correo, rol)
                try:
                    Register(usuario)
                    print("Usuario creado. ID: {}".format(usuario.id))
                except mysql.connector.IntegrityError:
                    print("No se pudo crear: ese correo ya está registrado.")
            pause()

        elif option == "2":
            show_records(
                usuarios_dao.get_all_users(),
                [
                    ("id", "ID"),
                    ("nombre", "Nombre"),
                    ("correo", "Correo"),
                    ("rol", "Rol"),
                ],
                separator="\n",
            )
            pause()

        elif option == "3":
            user_id = read_integer("ID del usuario a buscar: ")
            if user_id is not None:
                usuario = usuarios_dao.get_user_by_id(user_id)
                if usuario is None:
                    print("No se encontró ese usuario.")
                else:
                    show_records(
                        [usuario],
                        [
                            ("id", "ID"),
                            ("nombre", "Nombre"),
                            ("correo", "Correo"),
                            ("rol", "Rol"),
                        ],
                    )
            pause()

        elif option == "4":
            user_id = read_integer("ID del usuario a editar: ")
            if user_id is not None:
                usuario = usuarios_dao.get_user_by_id(user_id)
                if usuario is None:
                    print("No se encontró ese usuario.")
                else:
                    nombre = input(
                        "Nombre [{}]: ".format(usuario.nombre)
                    ).strip()
                    correo = input(
                        "Correo [{}]: ".format(usuario.correo)
                    ).strip()
                    rol = input(
                        "Rol [{}]: ".format(usuario.rol)
                    ).strip()
                    password = input(
                        "Nueva contraseña (Enter para mantenerla): "
                    )

                    usuario.nombre = nombre or usuario.nombre
                    usuario.correo = correo or usuario.correo
                    usuario.rol = rol or usuario.rol

                    if usuario.rol not in ("Agente", "Administrador"):
                        print("El rol debe ser Agente o Administrador.")
                    else:
                        try:
                            if UpdateUser(usuario, password or None):
                                print("Usuario actualizado.")
                            else:
                                print("No se realizaron cambios.")
                        except mysql.connector.IntegrityError:
                            print("No se pudo actualizar: ese correo ya está registrado.")
            pause()

        elif option == "5":
            user_id = read_integer("ID del usuario a eliminar: ")
            if user_id is not None:
                if usuarios_dao.delete_user(user_id):
                    print("Usuario eliminado.")
                else:
                    print("No se encontró ese usuario.")
            pause()

        elif option == "6":
            return

        else:
            print("Opción no válida.")
            pause()

