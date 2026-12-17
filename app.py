from flask import Flask, render_template, request
from datetime import datetime
from collections import deque
import os

app = Flask(__name__)

# Almacenamiento en memoria
eventos = deque()
credenciales = deque()

def registrar_evento(tipo):
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    eventos.appendleft((len(eventos) + 1, tipo, fecha))

def guardar_credenciales(usuario, contrasena):
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    credenciales.appendleft((len(credenciales) + 1, usuario, contrasena, fecha))
    registrar_evento(f"Credenciales capturadas: {usuario}")


# Rutas nuevas
@app.route("/")
def login():
    return render_template("login.html")

@app.route("/registro")
def registro():
    return render_template("signup.html")

@app.route("/home")
def home():
    return render_template("home.html")

# Ruta que RECIBE y GUARDA los datos del formulario
@app.route("/simular", methods=["POST"])
def simular():
    usuario = request.form["usuario"]
    contrasena = request.form["contrasena"]
    guardar_credenciales(usuario, contrasena)
    return render_template("home.html")


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000)),
        debug=False
    )
