import os
os.environ["SWI_HOME_DIR"] = "/usr/lib/swi-prolog"

from flask import Flask, render_template, request
from pyswip import Prolog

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
    },
    "monster": {"imagen": "monster.jpg", "descripcion": "Un brillante cirujano persigue a un sociópata."},
    "kaguyasama": {"imagen": "kaguyasama.jpg", "descripcion": "Dos genios orgullosos intentan que el otro confiese su amor primero."},
    "fruitsbasket": {"imagen": "fruitsbasket.jpg", "descripcion": "Una chica descubre el secreto de una familia maldita por el zodiaco chino."},
    "onepunchman": {"imagen": "onepunchman.jpg", "descripcion": "Un héroe que derrota a cualquier enemigo de un solo golpe."},
    "cyberpunk": {"imagen": "cyberpunk.jpg", "descripcion": "Un chico intenta sobrevivir en Night City convirtiéndose en un edgerunner."},
    "haikyuu": {"imagen": "haikyuu.jpg", "descripcion": "Pasión, esfuerzo y trabajo en equipo en el voleibol escolar."},
    "madeinabyss": {"imagen": "madeinabyss.jpg", "descripcion": "Un viaje sin retorno hacia las profundidades de un abismo misterioso."}
}

@app.route('/', methods=['GET', 'POST'])
def inicio():
    resultado = None
    descripcion = None
    imagen = None
    
    # Dejo esta variable en None por si tu archivo index.html todavía la requiere para evitar errores
    mensaje_lisp = None

    if request.method == 'POST':
        genero = request.form['genero']
        duracion = request.form['duracion']
        tono = request.form['tono']
        peleas = request.form['peleas']
        romance = request.form['romance']

        consulta = f"recomendar(X,{genero},{duracion},{tono},{peleas},{romance})"
        print("CONSULTA:", consulta)

        resultados = list(prolog.query(consulta))
        print("RESULTADOS:", resultados)

        if resultados:
            anime = str(resultados[0]['X']).lower().strip()
            print("ANIME:", anime)
            
            resultado = anime

            if anime in animes:
                descripcion = animes[anime]['descripcion']
                imagen = animes[anime]['imagen']
            else:
                # Fallback por si Prolog recomienda algo que no está en el diccionario
                descripcion = "Descripción no disponible por el momento."
                imagen = "default.jpg"
                
        else:
            resultado = "No se encontró recomendación"

    return render_template(
        'index.html',
        resultado=resultado,
        descripcion=descripcion,
        imagen=imagen,
        mensaje_lisp=mensaje_lisp
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)