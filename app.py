
from pathlib import Path

from flask import Flask, redirect, render_template, url_for
from livereload import Server
from datos import perfil, tecnologias as lista_tecnologias, categorias_tecnologias, proyectos as lista_proyectos, aprendizaje as lista_aprendizaje, contacto

# Crear aplicación Flask
app = Flask(__name__)


@app.context_processor
def utilidades_plantillas():
    """Funciones auxiliares disponibles en las plantillas Jinja2."""

    def archivo_estatico_existe(ruta):
        """Comprueba si un archivo existe dentro de la carpeta static."""
        if not ruta or not app.static_folder:
            return False
        return (Path(app.static_folder) / ruta).is_file()

    return {"archivo_estatico_existe": archivo_estatico_existe}


# Página principal
@app.route("/")
def index():
    return render_template(
        "index.html",
        perfil=perfil,
        tecnologias=lista_tecnologias,
        categorias_tecnologias=categorias_tecnologias,
        proyectos=lista_proyectos,
        aprendizaje=lista_aprendizaje,
        contacto=contacto,
    )

# Rutas antiguas: redirigen a la sección correspondiente de la página principal
@app.route("/sobre-mi")
def sobre_mi():
    return redirect(url_for("index") + "#sobre-mi")

@app.route("/tecnologias")
def tecnologias():
    return redirect(url_for("index") + "#tecnologias")

@app.route("/proyectos")
def proyectos():
    return redirect(url_for("index") + "#proyectos")

@app.route("/aprendizaje")
def aprendizaje():
    return redirect(url_for("index") + "#aprendizaje")

@app.route("/contacto")
def contacto_page():
    return redirect(url_for("index") + "#contacto")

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
