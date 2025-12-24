from flask import render_template, request, redirect, session
from modelos.usuario_model import registrar_usuario, verificar_usuario

def rutas_usuario(app):

    @app.route("/", methods=["GET", "POST"])
    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            user = verificar_usuario(
                request.form["correo"],
                request.form["contrasena"]
            )
            if user:
                session["usuario_id"] = user["id"]
                session["usuario_nombre"] = user["nombre"]
                return redirect("/contactos")
        return render_template("login.html")


    @app.route("/registro", methods=["GET", "POST"])
    def registro():
        if request.method == "POST":
            registrar_usuario(
                request.form["nombre"],
                request.form["correo"],
                request.form["contrasena"]
            )
            return redirect("/login")
        return render_template("registro.html")


    @app.route("/logout")
    def logout():
        session.clear()
        return redirect("/login")
