# web_app/app.py

import sys
import os
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from flask import Flask, render_template, request
from library_lib.models import *

app = Flask(__name__)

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
    return render_template("system_status.html", Sistema = Sistema_cargado)
    # status = Sistema_cargado.mostrar_estado_systema_as_text() + "\n"
    # return f"<pre>{status}</pre>"

@app.route("/search_user")
def search_book():
    return render_template("search_user.html")

@app.route("/search_user", methods=["POST"])
def search_user_process():
    nombre = request.form["nombre"]

    user_query = f"Is there any {nombre} in the list of users? Please if there is similarities give it as a hint!"
    search = client.chat.completions.create(
        model="openai/gpt-4o",  # you can also try "phi-3", "mistral", etc.
        messages=[
            {
                "role" : "system",
                "content" : "You must answer questions only considering the provided sources."
                "If the question is very similar to the source, please give it as a hint"
            },
            {
                "role" : "user",
                "content" : user_query + "\n Sources: \n" + Sistema_cargado.mostrar_estado_systema_as_text()
            }
        ]
    )
    return search.choices[0].message.content

@app.route("/book_recomendation")
def book_recomendation():
    return render_template("book_recomendation.html")

@app.route("/book_recomendation", methods=["POST"])
def book_recomendation_process():
    nombre = request.form["nombre"]

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # you can also try "phi-3", "mistral", etc.
        messages=[
            {"role": "user", "content": f"Dame info sobre este libro: {nombre}"}
        ],
    )
    return response.choices[0].message.content

# @app.route("/hello")
# def home():
#     print(f"ppppppppppppppp{Sistema_cargado.mostrar_estado_systema_as_text()}")
#     return render_template("hello.html", Sistema = Sistema_cargado)

if __name__ == "__main__":


    Sistema_cargado = SistemaBibliotecas.cargar_biblioteca("fitxer_biblioteques2.pkl")
        
    #Triadu = Sistema_cargado.sistema["Triadu"]

    client = OpenAI(
        base_url="https://models.github.ai/inference",  # ✅ Correct endpoint
        api_key=os.getenv("OPENAI_API_KEY"),
    )

    app.run(debug=True)

