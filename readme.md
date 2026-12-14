# Viajes Aventura

Aplicación de consola en Python para gestionar una agencia de viajes. Permite
administrar clientes, destinos, paquetes y reservas, además de gestionar
usuarios y revisar el historial de acceso. Los datos se guardan en MySQL y el
acceso al sistema se realiza mediante correo y contraseña.

esta aplicación fue creada por los estudiantes Miguel Burgos y Camila Ardiles para la materia Programación Orientada a Objetos con la Profesora Mariavictoria.

## Requisitos

- Python 3
- MySQL Server
- Acceso a Internet para consultar la conversión de precios a USD en el panel
  de paquetes

## Instalación en Windows

Abre PowerShell en la carpeta del proyecto y crea un entorno virtual:

```powershell
py -m venv .venv
```

Instala las dependencias usando el Python de ese entorno:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Configuración de MySQL

1. Inicia el servicio de MySQL.
2. Abre `database.sql` con MySQL Workbench y ejecútalo. El script crea la base
   `viajesaventura`, sus tablas y datos de ejemplo.
3. Copia la plantilla de variables de entorno:

   ```powershell
   Copy-Item .env.example .env
   ```

4. Edita `.env` con el host, puerto, nombre de la base de datos, usuario y
   contraseña de tu instalación local. No compartas ni subas ese archivo al
   repositorio; `.env` está excluido por `.gitignore`.

## Ejecutar

Desde la carpeta del proyecto, ejecuta:

```powershell
.\.venv\Scripts\python.exe main.py
```

Inicia sesión con un usuario que exista en la tabla `usuarios`. El rol
**Administrador** cuenta con operaciones CRUD; **Agente** puede consultar los
paneles y crear o actualizar reservas, pero no eliminarlas.