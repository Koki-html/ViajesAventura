import bcrypt
from src.dao.historial_DAO import HistorialDAO
from src.dao.usuarios_DAO import UsuariosDAO


def Login(mail, password):
    usuarios_dao = UsuariosDAO()
    user = usuarios_dao.get_user_by_email(mail)

    if user is None:
        return None

    password_hash = user.contrasena.encode("utf-8")
    if not bcrypt.checkpw(password.encode("utf-8"), password_hash):
        return None

    HistorialDAO().create_access_record(user.id)
    return user


def Register(user):
    user.contrasena = bcrypt.hashpw(
        user.contrasena.encode("utf-8"),
        bcrypt.gensalt(),
    ).decode("utf-8")
    return UsuariosDAO().create_user(user)


def UpdateUser(user, new_password=None):
    if new_password:
        user.contrasena = bcrypt.hashpw(
            new_password.encode("utf-8"),
            bcrypt.gensalt(),
        ).decode("utf-8")
    return UsuariosDAO().update_user(user)