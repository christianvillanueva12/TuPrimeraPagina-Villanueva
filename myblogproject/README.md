# Proyecto de Blog en Django

Este es una aplicación de blog sencilla construida con Django, que demuestra el patrón MVT, la herencia de plantillas HTML, múltiples modelos y formularios para la entrada de datos y la búsqueda.

## Estructura del Proyecto

-   `myblogproject/`: Directorio principal del proyecto Django.
    -   `settings.py`: Configuración del proyecto.
    -   `urls.py`: Configuración principal de URLs.
-   `blog/`: Aplicación Django para las funcionalidades del blog.
    -   `models.py`: Define los modelos Author, Category y Post.
    -   `forms.py`: Define los formularios para Author, Category, Post y Post Search.
    -   `views.py`: Contiene la lógica para manejar solicitudes y renderizar plantillas.
    -   `urls.py`: Configuración de URLs específica de la aplicación.
    -   `templates/blog/`: Plantillas HTML para el blog.
        -   `base.html`: Plantilla base con estructura y navegación comunes.
        -   `post_list.html`: Muestra una lista de todas las entradas.
        -   `author_form.html`, `category_form.html`, `post_form.html`: Plantillas reutilizables para crear nuevos autores, categorías y entradas.
        -   `post_search.html`: Formulario y resultados para buscar entradas.
        -   `post_detail.html`: Muestra los detalles de una sola entrada.

## Cómo Ejecutar el Proyecto

1.  **Clona el repositorio:**
    ```bash
    git clone <tu-link-repo-github>
    cd myblogproject
    ```

2.  **Crea un entorno virtual (recomendado):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: `venv\Scripts\activate`
    ```

3.  **Instala las dependencias:**
    ```bash
    pip install django
    ```

4.  **Aplica las migraciones:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

5.  **Crea un superusuario (opcional, para acceder al Admin de Django):**
    ```bash
    python manage.py createsuperuser
    ```

6.  **Ejecuta el servidor de desarrollo:**
    ```bash
    python manage.py runserver
    ```

    La aplicación será accesible en `http://127.0.0.1:8000/`

## Cómo Probar las Funcionalidades

Una vez que el servidor esté en funcionamiento:

1.  **Ver Todas las Entradas (Página de Inicio):**
    Navega a `http://127.0.0.1:8000/` (o `http://127.0.0.1:8000/blog/`). Esta página lista todas las entradas de blog existentes. Inicialmente, estará vacía.

2.  **Crear un Nuevo Autor:**
    Ve a `http://127.0.0.1:8000/author/new/` o haz clic en "Nuevo Autor" en la barra de navegación. Rellena el formulario y envíalo.

3.  **Crear una Nueva Categoría:**
    Ve a `http://127.0.0.1:8000/category/new/` o haz clic en "Nueva Categoría" en la barra de navegación. Rellena el formulario y envíalo.

4.  **Crear una Nueva Entrada:**
    Ve a `http://127.0.0.1:8000/post/new/` o haz clic en "Nueva Entrada" en la barra de navegación. **Asegúrate de haber creado al menos un Autor y una Categoría antes de crear una entrada**, ya que estos son campos obligatorios. Rellena el formulario y envíalo. Después de crear una entrada, deberías verla en la página de inicio.

5.  **Ver Detalles de una Entrada:**
    Desde la página de inicio (`http://127.0.0.1:8000/`), haz clic en el título de cualquier entrada para ver su contenido completo en `http://127.0.0.1:8000/post/<id_de_entrada>/`.

6.  **Buscar Entradas:**
    Ve a `http://127.0.0.1:8000/search/` o haz clic en "Buscar Entradas" en la barra de navegación. Ingresa una palabra clave (ej. una palabra del título o contenido de una entrada) en el cuadro de búsqueda y haz clic en "Buscar". Los resultados aparecerán debajo del formulario.

## Admin de Django (Opcional)

Puedes acceder a la interfaz de administración de Django en `http://127.0.0.1:8000/admin/` (si creaste un superusuario). Aquí puedes gestionar Autores, Categorías y Entradas directamente. Para hacerlos visibles en el admin, añade lo siguiente a `blog/admin.py`:

```python
# blog/admin.py
from django.contrib import admin
from .models import Author, Category, Post

admin.site.register(Author)
admin.site.register(Category)
admin.site.register(Post)