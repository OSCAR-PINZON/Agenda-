from flask import Flask
from controladores.usuario_controller import rutas_usuario
from controladores.contactos_controller import rutas_contactos

app = Flask(__name__)
app.secret_key = "agenda_secreta_verde"

rutas_usuario(app)
rutas_contactos(app)

if __name__ == "__main__":
    app.run(debug=True)
