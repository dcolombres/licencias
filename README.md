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

## Ejecución de la Aplicación (Recomendado)

La forma más sencilla y recomendada de ejecutar esta aplicación es usando **Docker**, ya que gestiona todas las dependencias y configuraciones automáticamente.

Para instrucciones detalladas, por favor, consulta el archivo: **[INSTRUCCIONES.md](INSTRUCCIONES.md)**.

## Desarrollo (Ejecución Manual)

Si prefieres ejecutar la aplicación manualmente, puedes usar los scripts de inicio rápido o seguir los pasos detallados.

### Scripts de Inicio Rápido (Recomendado para uso no-Docker)

Simplemente haz doble clic en el archivo correspondiente a tu sistema operativo:
*   En **macOS**: `start.command`
*   En **Windows**: `start.bat`

Estos scripts se encargarán de todo el proceso: crear/activar el entorno virtual, instalar las dependencias y lanzar la aplicación en su propia ventana.

### Pasos Detallados (Avanzado)

Si eres un desarrollador y prefieres controlar el proceso:

1.  **Asegúrate de tener Python 3.8+ instalado.**
2.  **Crea y activa un entorno virtual:**
    *   En macOS/Linux: `python3 -m venv venv` y luego `source venv/bin/activate`
    *   En Windows: `python -m venv venv` y luego `venv\Scripts\activate.bat`
3.  **Instala las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Inicia la aplicación:**
    ```bash
    python app.py
    ```
    Este comando abrirá una ventana de escritorio nativa con la aplicación ejecutándose dentro. La primera vez que se inicie, creará y poblará el archivo de base de datos `schedules.db`.