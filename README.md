# Portafolio profesional — Maximiliano Jara

Sitio One Page construido con Python, Flask y Jinja2. Incluye seis secciones
(Inicio, Sobre mí, Tecnologías, Proyectos, Aprendizaje y Contacto), navegación
por anclas y un menú móvil sin dependencias externas de JavaScript.

## Requisitos

- Python 3.13 (probado con 3.13.2)
- pip

## Instalación

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Ejecutar en desarrollo

Instala también LiveReload y arranca el servidor local:

```bash
pip install -r requirements-dev.txt
python app.py
```

Abre `http://localhost:5001`.

`python app.py` es **solo para desarrollo**: inicia LiveReload en el puerto 5001,
recarga el navegador al cambiar plantillas, CSS, JavaScript o Python y activa el
modo de recarga automática de LiveReload.

## Ejecutar en producción

Instala únicamente las dependencias de producción y sirve la aplicación con
Waitress (servidor WSGI, sin LiveReload y sin recarga automática):

```bash
pip install -r requirements.txt
waitress-serve --listen=0.0.0.0:8000 app:app
```

Ajusta `0.0.0.0:8000` según tu hosting. Para exponer el sitio con HTTPS y un
dominio, coloca Waitress detrás de un proxy inverso (Nginx, Caddy, etc.).

Notas importantes:

- **No uses `python app.py` en producción.** Ese comando arranca el servidor de
  desarrollo con LiveReload.
- `requirements.txt` no incluye `livereload`. La aplicación solo lo importa
  dentro de `ejecutar_desarrollo()`, por lo que el proceso WSGI de producción no
  lo necesita ni lo carga.
- El modo debug de Flask permanece desactivado en producción, incluso si el
  entorno define `FLASK_DEBUG=1`; el código fija `DEBUG=False`. Waitress no
  activa recarga automática.
- No hay credenciales ni claves API en el proyecto.

## Estructura

```
app.py                  Aplicación Flask, rutas y arranque de desarrollo
datos.py                Perfil, tecnologías, proyectos y contacto
requirements.txt        Dependencias de producción
requirements-dev.txt    Dependencias de desarrollo (incluye LiveReload)
static/css/estilos.css  Estilos del sitio
static/js/menu-movil.js Cierre automático del menú móvil
static/images/          Vista previa del proyecto
templates/              Plantilla base, One Page y parciales por sección
```
