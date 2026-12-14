import os
from decimal import Decimal, InvalidOperation


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPresione Enter para continuar...")


def read_menu_action(options):
    for number, (label, _) in enumerate(options, start=1):
        print("{}. {}".format(number, label))

    try:
        selection = int(input("Seleccione una opción: "))
    except ValueError:
        print("Ingrese un número válido.")
        return None

    if selection < 1 or selection > len(options):
        print("Opción fuera de rango.")
        return None

    return options[selection - 1][1]


def read_integer(prompt):
    try:
        value = int(input(prompt))
    except ValueError:
        print("Ingrese un número entero válido.")
        return None

    if value <= 0:
        print("El ID debe ser mayor que cero.")
        return None

    return value


def parse_integer(value):
    try:
        number = int(value)
    except ValueError:
        print("Ingrese un número entero válido.")
        return None

    if number <= 0:
        print("El ID debe ser mayor que cero.")
        return None

    return number


def read_decimal(prompt):
    try:
        value = Decimal(input(prompt))
    except InvalidOperation:
        print("Ingrese un número válido.")
        return None

    if not value.is_finite() or value < 0:
        print("El valor no puede ser negativo.")
        return None

    return value


def parse_id_list(value):
    value = value.strip()
    if not value or value.lower() in ("ninguno", "ninguna"):
        return []

    try:
        ids = [int(item.strip()) for item in value.split(",")]
    except ValueError:
        print("Ingrese IDs enteros separados por comas.")
        return None

    if any(item <= 0 for item in ids):
        print("Los IDs deben ser mayores que cero.")
        return None

    return list(dict.fromkeys(ids))


def parse_decimal(value):
    try:
        number = Decimal(value)
    except InvalidOperation:
        print("Ingrese un número válido.")
        return None

    if not number.is_finite() or number < 0:
        print("El valor no puede ser negativo.")
        return None

    return number


def show_records(records, fields, separator=" | "):
    if not records:
        print("No hay registros.")
        return

    for record in records:
        values = []
        for field, label in fields:
            if isinstance(record, dict):
                value = record.get(field)
            else:
                value = getattr(record, field, None)
            values.append("{}: {}".format(label, value))
        print(separator.join(values))
