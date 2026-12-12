# Portafolio profesional — Maximiliano Jara

Sitio One Page construido con Python, Flask y Jinja2. Presenta el perfil
profesional, las tecnologías en aprendizaje, los proyectos y el contacto en una
sola página con navegación por anclas.

## Características

- **One Page con seis secciones:** Inicio, Sobre mí, Tecnologías, Proyectos,
  Aprendizaje y Contacto, con IDs únicos y navegación por anclas.
- **Rutas cortas compatibles:** `/sobre-mi`, `/tecnologias`, `/proyectos`,
  `/aprendizaje` y `/contacto` redirigen a su sección de la página principal.
- **Diseño oscuro responsive** probado de 320 px a 1920 px, sin scroll
  horizontal.
- **Menú móvil sin dependencias** basado en `<details>/<summary>`, con cierre
  automático al seleccionar un enlace y navegación por teclado.
- **Contenido dinámico con Jinja2:** perfil, tecnologías, proyectos y
  aprendizaje se alimentan desde `datos.py`.
- **Accesibilidad:** un único `<h1>`, jerarquía de encabezados por secciones,
  enlace «Saltar al contenido», foco visible y enlaces externos con
  `rel="noopener noreferrer"`.
- **SEO:** `meta description`, Open Graph y Twitter Card con la captura real del
  portafolio.
- **Cabeceras de seguridad:** `X-Content-Type-Options`, `Referrer-Policy`,
  `X-Frame-Options` y `Content-Security-Policy` ajustada a los recursos reales.
- **Formulario de contacto deshabilitado:** se muestra como vista previa y no
  envía datos.

## Tecnologías

- Python 3.13 (probado con 3.13.2)
- Flask 3.1.3
- Jinja2 (incluido con Flask)
- HTML5 y CSS3
- JavaScript mínimo (solo cierre del menú móvil)
- Waitress 3.0.2 en producción
- LiveReload 2.7.1 en desarrollo

## Instalación local

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Ejecución en desarrollo

Instala también LiveReload y arranca el servidor local:

```bash
pip install -r requirements-dev.txt
python app.py
```

Abre `http://localhost:5001`.

`python app.py` es **solo para desarrollo**: inicia LiveReload en el puerto 5001,
recarga el navegador al cambiar plantillas, CSS, JavaScript o Python y activa la
CSP de desarrollo, que permite el script de recarga y el WebSocket local.

> Al fijar `DEBUG=False`, Jinja no recarga plantillas automáticamente. Tras
> editar archivos dentro de `templates/` hay que reiniciar `python app.py`. Los
> cambios de CSS y JavaScript sí se recargan en caliente.

## Ejecución en producción

Instala únicamente las dependencias de producción y sirve la aplicación con
Waitress (sin LiveReload y sin recarga automática):

```bash
pip install -r requirements.txt
waitress-serve --listen=0.0.0.0:8000 app:app
```

Ajusta `0.0.0.0:8000` según tu hosting. Para exponer el sitio con HTTPS y un
dominio, coloca Waitress detrás de un proxy inverso (Nginx, Caddy, etc.).

Notas:

- **No uses `python app.py` en producción.** Ese comando arranca el servidor de
  desarrollo con LiveReload.
- `requirements.txt` no incluye `livereload`: la aplicación solo lo importa
  dentro de `ejecutar_desarrollo()`.
- El modo debug permanece desactivado aunque el entorno defina
  `FLASK_DEBUG=1`.
- La CSP de producción solo permite recursos propios (`'self'`), sin
  `'unsafe-inline'`.

## Variables de entorno

| Variable | Obligatoria | Descripción |
|---|---|---|
| `PORTAFOLIO_SITE_URL` | No | URL pública del sitio, sin barra final. Ejemplo: `https://midominio.com`. |

Si `PORTAFOLIO_SITE_URL` está definida:

- Se emite `<link rel="canonical">` con la URL del sitio.
- Se emite `og:url`.
- `og:image` y `twitter:image` usan la URL absoluta de la captura real.

Si no está definida, no se publica ninguna URL canónica (nunca se usa
`localhost`) y las imágenes sociales quedan con ruta relativa hasta configurar
el dominio.

No hay credenciales, claves API ni secretos en el proyecto.

## Formulario de contacto

El formulario está **deshabilitado a propósito**: sus campos se envuelven en
`<fieldset disabled>` y el botón también está deshabilitado. Se muestra como
vista previa del diseño. Para habilitarlo hará falta una ruta `POST`, validación
en servidor, protección CSRF y limitación de intentos.

Mientras tanto, el contacto se realiza por correo electrónico, GitHub y
LinkedIn.

## Estructura

```
app.py                    Aplicación Flask, rutas, cabeceras y arranque de desarrollo
datos.py                  Perfil, tecnologías, proyectos y contacto
requirements.txt          Dependencias de producción
requirements-dev.txt      Dependencias de desarrollo (incluye LiveReload)
README.md                 Documentación del proyecto
static/css/estilos.css    Estilos del sitio
static/js/menu-movil.js   Cierre automático del menú móvil
static/images/            Captura real del portafolio para la vista previa social
static/favicon.svg        Icono del sitio
templates/base.html       Cabecera, metadatos, enlace de salto y pie de página
templates/index.html      Página One Page que incluye las seis secciones
templates/partials/       Parciales por sección
```

## Seguridad

- Sin credenciales ni claves API en el código.
- `.gitignore` excluye `.env`, entornos virtuales, caché y bases de datos.
- Cabeceras de seguridad aplicadas a todas las respuestas, incluidas las
  estáticas.
- Los enlaces externos usan `target="_blank"` y `rel="noopener noreferrer"`.
