# web_app/app.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from flask import Flask, render_template, request
from library_lib.models import *

app = Flask(__name__)

@app.route("/hello")
def home():
    return render_template("hello.html")

@app.route("/")
def base_prova():
    return render_template("index.html")

@app.route("/library_registration")
def library_registration_formular():
    return render_template("library_registration.html")

@app.route("/library_registration", methods=["POST"])
def user_registration_request():
    # Get the date from the form
    nombre = request.form["nombre"]
    address = request.form["address"]
    Sistema_cargado.registrar_biblioteca(nombre, address)
    resultado = Sistema_cargado.guardar_sistema("fitxer_biblioteques2.pkl")
    return "hola"


@app.route("/user_registration", methods=["GET"])
def user_registration_formular():
    return render_template("user_registration.html")

@app.route("/user_registration", methods=["POST"])
def user_registration_process():
    # Get the data from the form
    nombre = request.form["nombre"]
    Sistema_cargado.registrar_usuario(nombre)
    resultado = Sistema_cargado.guardar_sistema("fitxer_biblioteques2.pkl")
    resultado += f"\n Hola, {nombre}. Your user has been created"

    return f"<pre>{resultado}<pre>"

@app.route("/system_status", methods=["GET"])
def system_status():
    status = Sistema_cargado.mostrar_estado_systema_as_text() + "\n"
    return f"<pre>{status}</pre>"

@app.route("/search_book")
def search_book():
    return render_template("search_book.html")

@app.route("/search_book", methods=["POST"])
def search_book_process():
    nombre = request.form["nombre"]
    


if __name__ == "__main__":


    Sistema_cargado = SistemaBibliotecas.cargar_biblioteca("fitxer_biblioteques2.pkl")
        
    #Triadu = Sistema_cargado.sistema["Triadu"]

    app.run(debug=True)

