
from pathlib import Path

from flask import Flask, redirect, render_template, url_for
from datos import perfil, tecnologias as lista_tecnologias, categorias_tecnologias, proyectos as lista_proyectos, aprendizaje as lista_aprendizaje, contacto

# Crear aplicación Flask
app = Flask(__name__)

# La app no usa el depurador de Flask: LiveReload cubre el desarrollo local.
# Esto evita que una variable FLASK_DEBUG=1 active debug en producción.
app.config["DEBUG"] = False


@app.context_processor
def utilidades_plantillas():
    """Funciones auxiliares disponibles en las plantillas Jinja2."""

    def archivo_estatico_existe(ruta):
        """Comprueba si un archivo existe dentro de la carpeta static."""
        if not ruta or not app.static_folder:
            return False
        return (Path(app.static_folder) / ruta).is_file()

    return {
        "archivo_estatico_existe": archivo_estatico_existe,
        # Disponible en cualquier plantilla, incluida la cabecera.
        "contacto": contacto,
    }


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

# Servidor de desarrollo con recarga automática (solo uso local)
def ejecutar_desarrollo():
    """Inicia LiveReload en el puerto 5001 para desarrollo local."""
    # Importación local: producción no necesita ni carga livereload.
    from livereload import Server

    server = Server(app.wsgi_app)

    # Vigilar cambios en HTML
    server.watch("templates/**/*.html")

    # Vigilar cambios en CSS
    server.watch("static/**/*.css")

    # Vigilar cambios en JavaScript
    server.watch("static/**/*.js")

    # Vigilar cambios en Python
    server.watch("app.py")
    server.watch("datos.py")

    # Iniciar servidor de desarrollo
    server.serve(port=5001, debug=True)


if __name__ == "__main__":
    ejecutar_desarrollo()
