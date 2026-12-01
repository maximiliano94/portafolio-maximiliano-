
from flask import Flask, render_template
from livereload import Server
from datos import perfil, tecnologias as lista_tecnologias, proyectos as lista_proyectos, aprendizaje as lista_aprendizaje, contacto

# Crear aplicación Flask
app = Flask(__name__)

# Página principal
@app.route("/")
def index():
    return render_template("index.html", perfil=perfil)

# Página Sobre mí
@app.route("/sobre-mi")
def sobre_mi():
    return render_template("sobre_mi.html", perfil=perfil)

# Página Tecnologías
@app.route("/tecnologias")
def tecnologias():
    return render_template("tecnologias.html", perfil=perfil, tecnologias=lista_tecnologias)

# Página Proyectos
@app.route("/proyectos")
def proyectos():
    return render_template("proyectos.html", perfil=perfil, proyectos=lista_proyectos)

# Página Mi Aprendizaje
@app.route("/aprendizaje")
def aprendizaje():
    return render_template("aprendizaje.html", perfil=perfil, aprendizaje=lista_aprendizaje)

# Página Contacto
@app.route("/contacto")
def contacto_page():
    return render_template("contacto.html", perfil=perfil, contacto=contacto)

# Servidor de desarrollo con recarga automática
if __name__ == "__main__":
    server = Server(app.wsgi_app)

    # Vigilar cambios en HTML
    server.watch("templates/**/*.html")

    # Vigilar cambios en CSS
    server.watch("static/**/*.css")

    # Vigilar cambios en Python
    server.watch("app.py")
    server.watch("datos.py")

    # Iniciar servidor
    server.serve(port=5001, debug=True)
