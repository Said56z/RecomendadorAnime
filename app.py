from flask import Flask, render_template, request
from pyswip import Prolog
import subprocess

app = Flask(__name__)

# CONEXION PROLOG
prolog = Prolog()
prolog.consult("anime.pl")

# DATOS VISUALES
animes = {

    "naruto": {
        "imagen": "naruto.jpg",
        "descripcion": "Un ninja que busca convertirse en Hokage."
    },

    "onepiece": {
        "imagen": "onepiece.jpg",
        "descripcion": "Piratas en busca del legendario tesoro One Piece."
    },

    "deathnote": {
        "imagen": "deathnote.jpg",
        "descripcion": "Un estudiante obtiene un cuaderno mortal."
    },

    "attackontitan": {
        "imagen": "attackontitan.jpg",
        "descripcion": "La humanidad lucha contra gigantes."
    },

    "demonslayer": {
        "imagen": "demonslayer.jpg",
        "descripcion": "Cazadores de demonios y espadas."
    },

    "jujutsukaisen": {
        "imagen": "jujutsukaisen.jpg",
        "descripcion": "Hechiceros contra maldiciones."
    },

    "clannad": {
        "imagen": "clannad.jpg",
        "descripcion": "Drama emocional y familiar."
    },

    "toradora": {
        "imagen": "toradora.jpg",
        "descripcion": "Comedia romántica escolar."
    },

    "yourlieinapril": {
        "imagen": "yourlieinapril.jpg",
        "descripcion": "Música, romance y drama."
    },

    "spyxfamily": {
        "imagen": "spyxfamily.jpg",
        "descripcion": "Una familia falsa llena de secretos."
    },

    "fullmetal": {
        "imagen": "fullmetal.jpg",
        "descripcion": "Dos hermanos buscan recuperar sus cuerpos."
    },

    "vinlandsaga": {
        "imagen": "vinlandsaga.jpg",
        "descripcion": "Vikingos y venganza."
    }
}


@app.route('/', methods=['GET', 'POST'])
def inicio():

    resultado = None
    descripcion = None
    imagen = None
    app.run(debug=True)