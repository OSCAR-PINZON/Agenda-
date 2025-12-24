from config import conexion

def obtener_contactos(usuario_id):
    db = conexion()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM contactos WHERE usuario_id=%s", (usuario_id,))
    datos = cursor.fetchall()
    cursor.close()
    db.close()
    return datos


def agregar_contacto(usuario_id, nombre, correo, telefono, detalle):
    db = conexion()
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO contactos (usuario_id, nombre, correo, telefono, detalle)
        VALUES (%s,%s,%s,%s,%s)
    """, (usuario_id, nombre, correo, telefono, detalle))
    db.commit()
    cursor.close()
    db.close()


def eliminar_contacto(id):
    db = conexion()
    cursor = db.cursor()
    cursor.execute("DELETE FROM contactos WHERE id=%s", (id,))
    db.commit()
    cursor.close()
    db.close()


def obtener_contacto(id):
    db = conexion()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM contactos WHERE id=%s", (id,))
    dato = cursor.fetchone()
    cursor.close()
    db.close()
    return dato


def actualizar_contacto(id, nombre, correo, telefono, detalle):
    db = conexion()
    cursor = db.cursor()
    cursor.execute("""
        UPDATE contactos SET nombre=%s, correo=%s, telefono=%s, detalle=%s
        WHERE id=%s
    """, (nombre, correo, telefono, detalle, id))
    db.commit()
    cursor.close()
    db.close()
