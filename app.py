
import os
from datetime import datetime
from pathlib import Path

from flask import (
    Flask,
    redirect,
    render_template,
    url_for,
)

from datos import (
    perfil,
    tecnologias as lista_tecnologias,
    categorias_tecnologias,
    proyectos as lista_proyectos,
    aprendizaje as lista_aprendizaje,
    servicios as lista_servicios,
    pasos_servicios as lista_pasos_servicios,
    contacto,
)

# Crear aplicación Flask.
# Vercel ignora app.static_folder y sirve public/** desde su CDN.
# Al situar los estáticos en public/static, las URLs /static/... no cambian.
app = Flask(__name__, static_folder="public/static")

# La app no usa el depurador de Flask: LiveReload cubre el desarrollo local.
# Esto evita que una variable FLASK_DEBUG=1 active debug en producción.
app.config["DEBUG"] = False

# URL pública opcional. Sin dominio definitivo no se emiten canonical ni og:url.
app.config["SITE_URL"] = os.environ.get("PORTAFOLIO_SITE_URL", "").strip().rstrip("/")

# Entorno lógico de ejecución: "desarrollo" habilita la CSP que necesita LiveReload.
app.config["ENTORNO"] = "produccion"


def politica_seguridad_contenido():
    """CSP ajustada a los recursos reales: CSS, JS e imágenes locales."""
    directivas = [
        "default-src 'self'",
        "base-uri 'self'",
        "object-src 'none'",
        "frame-ancestors 'none'",
        "form-action 'self'",
        "img-src 'self' data:",
        "style-src 'self'",
        "font-src 'self'",
        "script-src 'self'",
        "connect-src 'self'",
    ]

    if app.config.get("ENTORNO") == "desarrollo":
        # LiveReload inserta un script inline y abre un WebSocket en localhost.
        reemplazos = {
            "script-src 'self'": "script-src 'self' 'unsafe-inline'",
            "connect-src 'self'": (
                "connect-src 'self' ws://localhost:5001 ws://127.0.0.1:5001"
            ),
        }
        directivas = [reemplazos.get(directiva, directiva) for directiva in directivas]

    return "; ".join(directivas)


@app.after_request
def cabeceras_seguridad(respuesta):
    """Cabeceras de seguridad para todas las respuestas, incluidas las estáticas."""
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    respuesta.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    respuesta.headers["X-Frame-Options"] = "DENY"
    respuesta.headers["Content-Security-Policy"] = politica_seguridad_contenido()
    return respuesta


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
        # Año actual para el footer: se calcula en el servidor, no en JS.
        "anio_actual": datetime.now().year,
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
        servicios=lista_servicios,
        pasos_servicios=lista_pasos_servicios,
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
    # CSP de desarrollo: permite la recarga automática de LiveReload.
    app.config["ENTORNO"] = "desarrollo"

    # Recarga de plantillas Jinja2 sin reiniciar el proceso.
    # Se activa solo aquí: Waitress importa la app sin llamar a esta función,
    # así que producción conserva el almacenamiento en caché y debug=False.
    app.config["TEMPLATES_AUTO_RELOAD"] = True
    app.jinja_env.auto_reload = True

    # Importación local: producción no necesita ni carga livereload.
    from livereload import Server

    server = Server(app.wsgi_app)

    # Vigilar cambios en HTML
    server.watch("templates/**/*.html")

    # Vigilar cambios en CSS
    server.watch("public/static/**/*.css")

    # Vigilar cambios en JavaScript
    server.watch("public/static/**/*.js")

    # Vigilar cambios en Python
    server.watch("app.py")
    server.watch("datos.py")

    # Iniciar servidor de desarrollo
    server.serve(port=5001, debug=True)


if __name__ == "__main__":
    ejecutar_desarrollo()
