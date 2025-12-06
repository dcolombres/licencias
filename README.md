# Calendario de Licencias y Horarios

Esta aplicación web permite visualizar licencias registradas en Redmine y gestionar horarios fijos recurrentes (como Home Office y PR) en un calendario interactivo.

## Características Principales

*   **Integración con Redmine:** Obtiene y muestra licencias y vacaciones directamente desde la API de Redmine.
*   **Gestión de Horarios Fijos:**
    *   Interfaz web dedicada (`/edit`) para añadir, editar y eliminar horarios fijos para categorías como "Home Office" (HO) y "PR".
    *   Los horarios se guardan en una base de datos **SQLite** (`schedules.db`) para persistencia.
*   **Visualización Unificada:**
    *   **Calendario Interactivo:** Muestra tanto las licencias de Redmine como los horarios fijos, con vistas de mes, semana y lista.
    *   **Listado Filtrado:** Un listado en la página principal muestra únicamente las licencias (vacaciones, etc.), excluyendo los horarios fijos para una vista más limpia.
*   **Codificación por Colores:** Los eventos se colorean automáticamente según su categoría y estado:
    *   **Activa:** Licencias en curso.
    *   **No Iniciada:** Licencias futuras.
    *   **Home Office:** Horarios de HO.
    *   **PR:** Horarios de PR.
    *   **Terminada:** Licencias pasadas.
*   **Búsqueda y Filtro:** Un buscador dinámico permite filtrar eventos en tiempo real en ambas vistas (calendario y listado).

## Tecnología Utilizada

*   **Backend:** Python con Flask.
*   **Frontend:** HTML, Bootstrap 5, FullCalendar.
*   **Base de Datos:** SQLite.
*   **Contenerización:** Docker y Docker Compose.

## Ejecución de la Aplicación

Tienes dos opciones principales para ejecutar la aplicación, elige la que mejor se adapte a tus necesidades.

### Opción 1: Scripts de Inicio Rápido (Recomendado para Windows/macOS)

Esta es la forma más sencilla de empezar si no tienes Docker. Simplemente haz doble clic en el archivo correspondiente a tu sistema operativo:

*   **En Windows:** `start.bat`
    *   Este script es **totalmente automatizado**. Si no tienes la versión correcta de Python (3.13), la descargará e instalará por ti. Luego, creará un entorno virtual, instalará las dependencias y lanzará la aplicación en una ventana de escritorio.
*   **En macOS:** `start.command`
    *   Este script también automatiza la configuración, pero asume que ya tienes Python 3 instalado.

### Opción 2: Usando Docker (Multiplataforma)

Esta opción es ideal si ya tienes Docker instalado o si quieres un entorno completamente aislado. Docker se encarga de todas las dependencias y configuraciones.

Para instrucciones detalladas sobre cómo usar Docker, por favor, consulta el archivo:
**[INSTRUCCIONES.md](INSTRUCCIONES.md)**