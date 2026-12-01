# Curso Python Fullstack · IPIA 2025

Material y tareas del bootcamp **Python Fullstack de IPIA** (2025), reunidos en un solo repositorio. Es un archivo de aprendizaje: muestra el recorrido, no proyectos mantenidos.

## Estructura

| Carpeta | Contenido |
|---|---|
| `course/examples/` | Ejemplos de clase (Python y notebooks) |
| `course/html-notes/` | Apuntes y ejercicios de HTML, CSS, JavaScript y Bootstrap |
| `course/react/` | Proyectos de React |
| `course/sql/` | Ejercicios de SQL |
| `course/submitted/` | Tareas entregadas |
| `course/pending/` | Tareas que quedaron pendientes |
| `course/workspace/` | Tablón de trabajo de clase |
| `assignments/` | Tareas que tenían repositorio propio (tabla siguiente) |

## Tareas con repositorio propio

| Carpeta | Qué es | Tecnologías |
|---|---|---|
| `drf-api/` | API REST de una biblioteca | Django REST Framework |
| `django-login-auth/` | Login y autenticación con un frontend aparte (CORS) | Django, JavaScript |
| `django-ecommerce/` | Tienda con clientes, productos y ventas | Django |
| `django-double-project/` | Dos proyectos Django en uno: una tienda y una app nueva | Django |
| `django-academy/` | Ejercicios básicos | Django |
| `pokemon-app/` | App con formularios y vistas genéricas (`CreateView`) | Django |
| `i18n-theme/` | Plantilla con internacionalización y tema | React, Vite |
| `matplotlib-exercises/` | Análisis del dataset del Titanic | Jupyter, pandas, Matplotlib |
| `csv-cleaning/` | Limpieza y normalización de un CSV, y regresión lineal | Jupyter, pandas, scikit-learn |
| `nero-cars/` | Proyecto final hecho en pareja: web, API y base de datos de coches | JavaScript, PostgreSQL, Docker |

## Qué se retiró al unificar

Para que el repositorio sea ligero y no publique datos personales:

- **Dependencias y archivos generados** (`node_modules`, `dist`, `build`, `__pycache__`): se recuperan con `npm install` o `pip install`.
- **Bases de datos de desarrollo** (`db.sqlite3`): se regeneran con `python manage.py migrate`.
- **Multimedia** (unos 118 MB): música, comprimidos e imágenes de más de 100 KB, entre ellas las fotos de `nero-cars`. Algunas páginas se verán sin esas imágenes.
- **El dataset de `nero-cars`** (`backups/coches.csv`, 12 MB).
- **Páginas con datos personales** (currículums).

Los `SECRET_KEY` que aparecen en los `settings.py` son de desarrollo: no deben usarse en producción.

## Origen

Unifica 12 repositorios anteriores (`Curso_IPIA_Python_2025` y las tareas `Tarea_IPIA_*`), sin su historial. `Tarea_IPIA_Regresion_Lineal` contenía el mismo notebook que `csv-cleaning/`, así que no tiene carpeta propia.
