from config import conexion
import hashlib

def registrar_usuario(nombre, correo, contrasena):
    db = conexion()
    cursor = db.cursor()

    clave = hashlib.sha256(contrasena.encode()).hexdigest()

    cursor.execute(
        "INSERT INTO usuarios (nombre, correo, contrasena_hash) VALUES (%s,%s,%s)",
        (nombre, correo, clave)
    )
    db.commit()
    cursor.close()
    db.close()


def verificar_usuario(correo, contrasena):
    db = conexion()
    cursor = db.cursor(dictionary=True)

    clave = hashlib.sha256(contrasena.encode()).hexdigest()

    cursor.execute(
        "SELECT * FROM usuarios WHERE correo=%s AND contrasena_hash=%s",
        (correo, clave)
    )
    usuario = cursor.fetchone()

    cursor.close()
    db.close()
    return usuario
