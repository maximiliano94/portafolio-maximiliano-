# Portafolio profesional — Maximiliano Jara García

Portafolio personal **One Page** desarrollado con Python, Flask y Jinja2. Reúne
perfil, tecnologías en aprendizaje, proyectos, ruta de aprendizaje, servicios
informáticos y contacto en una sola página con navegación por anclas, diseño
oscuro responsive y contenido generado dinámicamente desde Python.

![Vista previa del portafolio](public/static/images/portafolio-preview.webp)

---

## Descripción

Sitio web personal pensado como carta de presentación profesional. Está
construido sobre Flask y Jinja2: los datos de perfil, tecnologías, proyectos,
aprendizaje, servicios y contacto viven en `datos.py` y las plantillas los
renderizan mediante ciclos y condicionales, sin duplicar contenido en el HTML.

El proyecto combina una interfaz estática y ligera (HTML5, CSS3 y un único
script de 16 líneas) con una capa de servidor que aplica cabeceras de seguridad
y metadatos SEO. No usa base de datos, panel de administración ni frameworks de
frontend.

## Objetivo del proyecto

- Presentar de forma clara el perfil de **desarrollador en formación** y el
  objetivo de convertirse en **IA Engineer**.
- Documentar la ruta de aprendizaje real: Python, Flask, Jinja2, Git y GitHub.
- Mostrar proyectos prácticos construidos mientras se aprende.
- Presentar los **servicios informáticos** como actividad complementaria:
  instalación, configuración, optimización y soporte de software.
- Facilitar el contacto profesional por correo, GitHub y LinkedIn.
- Servir como ejercicio de buenas prácticas: accesibilidad, SEO, seguridad y
  separación entre datos, lógica y presentación.

## Stack tecnológico

| Tecnología | Versión | Uso en el proyecto |
|---|---|---|
| Python | 3.13.2 | Lenguaje del servidor y de los datos |
| Flask | 3.1.3 | Rutas, renderizado y cabeceras HTTP |
| Jinja2 | 3.1.6 | Plantillas, ciclos y condicionales |
| HTML5 | — | Estructura semántica de la página |
| CSS3 | — | Diseño oscuro, grid/flexbox y responsive |
| JavaScript | — | Solo cierre automático del menú móvil |
| Git y GitHub | — | Control de versiones y alojamiento del código |
| LiveReload | 2.7.1 | Recarga automática en desarrollo |
| Waitress | 3.0.2 | Servidor WSGI en producción |

Las versiones de Python, Flask y Jinja2 corresponden al entorno con el que se
desarrolló y verificó el proyecto.

## Características principales

### One Page y navegación

- Siete secciones con IDs únicos: **Inicio**, **Sobre mí**, **Tecnologías**,
  **Proyectos**, **Aprendizaje**, **Servicios** y **Contacto**.
- Navegación por anclas desde la cabecera y desde el menú móvil.
- Desplazamiento suave (`scroll-behavior: smooth`), desactivado automáticamente
  cuando el sistema pide movimiento reducido (`prefers-reduced-motion`).
- Compensación de la cabecera fija mediante `scroll-margin-top`, para que el
  título de cada sección no quede oculto al saltar.
- Rutas cortas compatibles que redirigen a su sección: `/sobre-mi`,
  `/tecnologias`, `/proyectos`, `/aprendizaje` y `/contacto`.

### Contenido dinámico con Jinja2

- `datos.py` centraliza perfil, tecnologías, proyectos, aprendizaje, servicios y
  contacto.
- Las tarjetas de tecnologías se agrupan por categoría y muestran su estado.
- Las tarjetas de proyectos incluyen vista previa, etiquetas de tecnologías,
  estado y enlace al repositorio.
- La sección Aprendizaje se representa como **línea de tiempo** con el estado de
  cada etapa.
- La sección Servicios genera sus siete tarjetas y sus tres etapas de trabajo
  desde listas de `datos.py`.
- La cabecera reutiliza el mismo objeto de contacto, sin duplicar enlaces.

### Diseño responsive y menú móvil

- Diseño oscuro con grid y flexbox, verificado en **375, 768, 900, 1024, 1366**
  **y 1920 px** sin desplazamiento horizontal.
- Menú móvil sin dependencias basado en `<details>/<summary>`.
- `public/static/js/menu-movil.js` cierra el menú al seleccionar un enlace, sin
  interceptar el clic: conserva el ancla, el desplazamiento suave y el teclado.
- Navegación de escritorio visible en pantallas grandes y menú móvil por debajo
  de 1024 px.

### Servicios informáticos

- Siete tarjetas con nombre, descripción breve, precio referencial desde el que
  parte cada servicio y modalidad de atención.
- **Optimización de PC Gamer** se destaca con un acento celeste discreto, sin
  prometer valores de FPS ni mejoras medidas.
- Aviso de precios referenciales y bloque **«¿Cómo trabajo?»** con las etapas de
  diagnóstico, cotización y entrega.
- La sección es solo informativa: no incluye carrito, pagos, reservas,
  formularios ni botones de contratación.
- Los servicios son una actividad complementaria al objetivo profesional de
  desarrollo y análisis.

### Accesibilidad

- Un único `<h1>` y jerarquía coherente de encabezados (`h2`, `h3`, `h4`).
- Enlace **«Saltar al contenido»** como primer elemento navegable, visible solo
  al recibir foco, con destino a `<main id="contenido-principal">`.
- Foco visible y etiquetas `aria-*` en elementos interactivos.
- Enlaces externos con `target="_blank"` y `rel="noopener noreferrer"`.

### SEO y seguridad

- `meta description`, Open Graph y Twitter Card con la captura real del sitio.
- `canonical` y `og:url` solo se emiten si existe una URL pública configurada.
- Cabeceras en todas las respuestas, incluidas las estáticas:
  - `X-Content-Type-Options: nosniff`
  - `Referrer-Policy: strict-origin-when-cross-origin`
  - `X-Frame-Options: DENY`
  - `Content-Security-Policy` ajustada a los recursos reales
- La CSP de producción solo permite recursos propios (`'self'`). La de
  desarrollo añade lo mínimo que necesita LiveReload.

### Contacto

La sección de contacto muestra un texto profesional y el correo electrónico
como texto visible y seleccionable. No incluye formulario, campos, botones,
enlaces `mailto` ni iconos interactivos. Las demás vías profesionales (GitHub y
LinkedIn) siguen disponibles en la cabecera del sitio.

## Estructura de carpetas

```
portafolio-maximiliano-/
├── app.py                      Aplicación Flask, rutas, cabeceras y arranque de desarrollo
├── datos.py                    Perfil, tecnologías, proyectos, aprendizaje, servicios y contacto
├── perfil.py                   Ejercicio de Python independiente (no forma parte de la app)
├── requirements.txt            Dependencias de producción
├── requirements-dev.txt        Dependencias de desarrollo (incluye LiveReload)
├── README.md                   Documentación del proyecto
├── vercel.json                 Configuración de Vercel (función, plantillas y cabeceras)
├── .python-version             Versión de Python para Vercel (3.13)
├── .vercelignore               Archivos excluidos del despliegue
├── .gitignore                  Excluye entornos virtuales, caché, .env y bases de datos
├── public/
│   └── static/                 Archivos estáticos servidos por el CDN de Vercel
│       ├── css/estilos.css     Estilos del sitio y ajustes responsive
│       ├── js/menu-movil.js    Cierre automático del menú móvil
│       ├── images/
│       │   └── portafolio-preview.webp   Captura real para la vista previa social
│       └── favicon.svg         Icono del sitio
└── templates/
    ├── base.html               Cabecera, metadatos, enlace de salto y pie de página
    ├── index.html              Página One Page que incluye las siete secciones
    └── partials/
        ├── _sobre_mi.html
        ├── _tecnologias.html
        ├── _proyectos.html
        ├── _aprendizaje.html
        ├── _servicios.html
        └── _contacto.html
```

## Instalación y configuración

### Requisitos previos

- Python 3.13 o superior.
- Git (opcional, para clonar el repositorio).

### 1. Clonar el repositorio

```bash
git clone https://github.com/maximiliano94/portafolio-maximiliano-.git
cd portafolio-maximiliano-
```

### 2. Crear y activar un entorno virtual

En Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependencias

Para desarrollo:

```bash
pip install -r requirements-dev.txt
```

Para producción:

```bash
pip install -r requirements.txt
```

### Variables de entorno

| Variable | Obligatoria | Descripción |
|---|---|---|
| `PORTAFOLIO_SITE_URL` | No | URL pública del sitio, sin barra final. Ejemplo: `https://midominio.com`. |

Si `PORTAFOLIO_SITE_URL` está definida:

- Se emite `<link rel="canonical">`.
- Se emite `og:url`.
- `og:image` y `twitter:image` usan la URL absoluta de la captura real.

Si no está definida, no se publica ninguna URL canónica (nunca se usa
`localhost`) y las imágenes sociales quedan con ruta relativa hasta configurar
el dominio.

El proyecto **no contiene credenciales, claves API ni secretos**.

## Ejecución en desarrollo

Con el entorno virtual activo y las dependencias de desarrollo instaladas:

```bash
python app.py
```

Abre `http://localhost:5001`.

`python app.py` es **solo para desarrollo**:

- Inicia LiveReload en el puerto 5001.
- Recarga el navegador al cambiar HTML, CSS, JavaScript o Python.
- Recarga las plantillas Jinja2 **sin reiniciar el proceso**.
- Activa la CSP de desarrollo, que permite el script de recarga y el WebSocket
  local.

Los cambios en `app.py` o `datos.py` reinician el proceso automáticamente; los
cambios en `templates/`, `public/static/css/` y `public/static/js/` se reflejan
en caliente.

## Ejecución en producción

Instala únicamente las dependencias de producción y sirve la aplicación con
Waitress:

```bash
pip install -r requirements.txt
waitress-serve --listen=0.0.0.0:8000 app:app
```

Ajusta `0.0.0.0:8000` según tu hosting. Para exponer el sitio con HTTPS y un
dominio, coloca Waitress detrás de un proxy inverso (Nginx, Caddy, etc.).

Notas:

- **No uses `python app.py` en producción**: arranca el servidor de desarrollo
  con LiveReload.
- `requirements.txt` no incluye `livereload`; la aplicación solo lo importa
  dentro de `ejecutar_desarrollo()`.
- El modo debug permanece desactivado aunque el entorno defina
  `FLASK_DEBUG=1`.
- `TEMPLATES_AUTO_RELOAD` solo se activa en el arranque de desarrollo; con
  Waitress, Jinja2 mantiene el almacenamiento en caché.
- La CSP de producción no incluye `'unsafe-inline'`.

## Despliegue en Vercel

El proyecto está preparado para la detección automática de Flask de Vercel.
Vercel localiza `app.py` en la raíz y expone la instancia `app` como una única
función; no se necesita `api/index.py` ni un comando de arranque.

Configuración incluida en el repositorio:

| Archivo | Función |
|---|---|
| `vercel.json` | Incluye `templates/**` y `public/static/**` en la función, excluye archivos de desarrollo y añade cabeceras a `/static/**` |
| `.python-version` | Fija Python 3.13, la versión usada en desarrollo |
| `.vercelignore` | Evita subir entornos virtuales, caché, `.env`, `perfil.py` y `requirements-dev.txt` |

Los estáticos viven en `public/static/`, porque Vercel sirve `public/**` desde su
CDN e ignora `app.static_folder`. Flask se configura con
`static_folder="public/static"`, de modo que en local las URLs siguen siendo
`/static/...` y coinciden con las de Vercel.

### Configuración del proyecto en Vercel

- **Framework Preset:** Flask (se detecta automáticamente).
- **Root Directory:** la raíz del repositorio.
- **Build Command:** vacío.
- **Output Directory:** vacío.
- **Install Command:** `pip install -r requirements.txt` (valor por defecto).
- **Production Branch:** `produccion`.
- **Variable de entorno:** `PORTAFOLIO_SITE_URL` con el dominio final, cuando
  exista. Sin ella no se emiten `canonical` ni `og:url`.

`waitress` permanece en `requirements.txt` para producción local, pero Vercel no
lo usa: la plataforma ejecuta la aplicación con su propio runtime WSGI.
LiveReload solo se importa dentro de `ejecutar_desarrollo()`, por lo que no se
carga en Vercel.

### Comandos de despliegue

Con Vercel CLI instalado y el proyecto enlazado:

```bash
vercel          # despliegue de previsualización
vercel --prod   # despliegue de producción
```

También puedes importar el repositorio desde el panel de Vercel y seleccionar la
rama `produccion` como rama de producción.

> El despliegue todavía no se ha verificado en Vercel. Este README no afirma que
> el sitio esté publicado ni incluye una URL pública.

## Captura de pantalla

Vista previa real de la página de inicio, usada también como imagen social:

![Captura del portafolio de Maximiliano Jara](public/static/images/portafolio-preview.webp)

Archivo: `public/static/images/portafolio-preview.webp` (1280 × 720).

## Estado del proyecto

**En desarrollo activo.** El sitio funciona localmente y con Waitress, y las
secciones se alimentan de datos reales.

| Área | Estado |
|---|---|
| One Page y navegación | Completado |
| Diseño responsive y menú móvil | Completado |
| Contenido dinámico con Jinja2 | Completado |
| Accesibilidad, SEO y cabeceras | Completado |
| Servicios informáticos | Siete tarjetas, aviso de precios y proceso de trabajo |
| Contacto | Texto profesional y correo visible, sin formulario |
| Publicación en Vercel | Configuración preparada, pendiente de verificar en Vercel |

La configuración para Vercel (`vercel.json`, `.python-version` y estáticos en
`public/static/`) está preparada y validada localmente. **Todavía no se ha
desplegado ni verificado en Vercel**, por lo que no existe una URL pública
confirmada.

## Autor y enlaces profesionales

**Maximiliano Jara García** — Desarrollador en formación · Futuro IA Engineer.

- GitHub: [github.com/maximiliano94](https://github.com/maximiliano94)
- LinkedIn: [maximilaino-jara-garcia-a72a3815a](https://www.linkedin.com/in/maximilaino-jara-garcia-a72a3815a/)
- Correo: [maximiliano.jara_2803@hotmail.cl](mailto:maximiliano.jara_2803@hotmail.cl)
