from flask import render_template, request, redirect, session
from modelos.contactos_model import *

def rutas_contactos(app):

    @app.route("/contactos")
    def contactos():
        if "usuario_id" not in session:
            return redirect("/login")
        lista = obtener_contactos(session["usuario_id"])
        return render_template("contactos.html", contactos=lista)


    @app.route("/contactos/nuevo", methods=["GET", "POST"])
    def nuevo():
        if request.method == "POST":
            agregar_contacto(
                session["usuario_id"],
                request.form["nombre"],
                request.form["correo"],
                request.form["telefono"],
                request.form["detalle"]
            )
            return redirect("/contactos")
        return render_template("formulario_contacto.html", contacto=None)


    @app.route("/contactos/editar/<int:id>", methods=["GET", "POST"])
    def editar(id):
        if request.method == "POST":
            actualizar_contacto(
                id,
                request.form["nombre"],
                request.form["correo"],
                request.form["telefono"],
                request.form["detalle"]
            )
            return redirect("/contactos")
        contacto = obtener_contacto(id)
        return render_template("formulario_contacto.html", contacto=contacto)


    @app.route("/contactos/eliminar/<int:id>")
    def eliminar(id):
        eliminar_contacto(id)
        return redirect("/contactos")
