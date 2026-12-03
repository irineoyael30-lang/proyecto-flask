from flask import Flask, render_template
from datetime import datetime
import sqlite3

app = Flask(__name__)


# CONEXIÓN A LA BASE DE DATOS
def conectar_db():
    return sqlite3.connect("laboratorio.db")


# CREAR BASE DE DATOS
def crear_base_datos():
    conexion = conectar_db()

    conexion.execute("""
        CREATE TABLE IF NOT EXISTS eventos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT NOT NULL,
            fecha TEXT NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()


# REGISTRAR EVENTOS
def registrar_evento(tipo):
    conexion = conectar_db()

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conexion.execute(
        "INSERT INTO eventos (tipo, fecha) VALUES (?, ?)",
        (tipo, fecha)
    )

    conexion.commit()
    conexion.close()


# PÁGINA PRINCIPAL
@app.route("/")
def inicio():
    return render_template("index.html")


# FEED EDUCATIVO
@app.route("/inicio")
def pagina_inicio():
    return render_template("inicio.html")


# SIMULACIÓN EDUCATIVA
@app.route("/simular", methods=["POST"])
def simular():
    registrar_evento("Simulación educativa iniciada")
    return render_template("resultado.html")


# PANEL DE EVENTOS
@app.route("/panel")
def panel():
    conexion = conectar_db()

    eventos = conexion.execute(
        "SELECT * FROM eventos ORDER BY id DESC"
    ).fetchall()

    conexion.close()

    return render_template("panel.html", eventos=eventos)


# INICIAR APLICACIÓN
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )