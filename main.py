import os
import time

from src.controllers.authcontroller import Login
from src.views.menu_main import Menu

while True:
    
    os.system("cls" if os.name == "nt" else "clear")
    print("===========================-========================")
    print("           Bienvenido a Viajes Aventura             ")
    print("===========================-========================")
    
    username = input("Ingrese su Correo (correo@ejemplo.com): ")
    while True:
        password = input("Ingrese su contraseña: ")
        if len(password) > 72:
            print("La contraseña no puede tener más de 72 caracteres.")
        else:
            break

    user = Login(username, password)
    if not user:
        print("Credenciales incorrectas. Inténtelo de nuevo.")
    else:
        print(f"Bienvenido, {user.nombre}!")
        print("Accediendo al menú principal...")
        Menu(user.rol)
        
    time.sleep(2)  # Pausa de 2 segundos antes de limpiar la pantalla
        