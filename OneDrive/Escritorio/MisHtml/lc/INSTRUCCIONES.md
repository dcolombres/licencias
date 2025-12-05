# Guía de Ejecución

Esta guía te ayudará a poner en marcha la aplicación. Tienes dos opciones principales:

### Opción 1: Scripts de Inicio Rápido (Recomendado para Windows/macOS)

Esta es la forma más sencilla si no tienes Docker. Los scripts automatizan todo el proceso.

*   **En Windows:** Simplemente haz doble clic en `start.bat`.
    *   El script se encargará de todo, incluso de descargar e instalar Python si no lo tienes.
*   **En macOS:** Haz doble clic en `start.command`.

### Opción 2: Usando Docker (Multiplataforma)

Si ya tienes Docker instalado, puedes usarlo para ejecutar la aplicación en un entorno aislado.

---

## Instrucciones para Docker

A continuación se detalla cómo ejecutar la aplicación con Docker.

### Requisitos Previos

El único requisito es tener **Docker Desktop** instalado en tu sistema.
- **[Descargar Docker Desktop](https://www.docker.com/products/docker-desktop/)**

### Pasos de Ejecución con Docker

1.  **Abre una Terminal:** Navega hasta la carpeta raíz del proyecto.
2.  **Inicia la Aplicación:** Ejecuta el comando `docker-compose up --build`.
3.  **Accede a la Aplicación:** Abre tu navegador y ve a [http://localhost:5000](http://localhost:5000).

Para más detalles sobre la gestión de horarios y cómo detener la aplicación, sigue leyendo las secciones a continuación.

---

## Gestión de Horarios Fijos

Esta aplicación te permite gestionar días fijos recurrentes para "Home Office" (HO) y "PR".

### Cómo Editar los Horarios

1.  Una vez que la aplicación esté en marcha, verás un botón **"Editar Horarios Fijos"** en la esquina superior derecha de la página principal.
2.  Haz clic en él para ir a la página de edición.
3.  En esta página, verás dos tablas (una para HO y otra para PR) con la lista de personas y checkboxes para cada día de la semana (Lunes a Viernes).
4.  Puedes añadir nuevas personas, marcar/desmarcar los días que necesites y, cuando termines, hacer clic en el botón **"Guardar Todos los Cambios"**.

### Base de Datos

Los horarios se guardan en un archivo llamado `schedules.db` que se creará automáticamente en la carpeta del proyecto. Si borras este archivo, la aplicación lo recreará la próxima vez que se inicie, restaurando la lista original de Home Office que venía preconfigurada.

---

## Cómo Detener la Aplicación

Para detener la aplicación, vuelve a la terminal donde ejecutaste el comando `docker-compose up` y presiona las teclas `Ctrl + C`.

Si quieres detener y eliminar el contenedor, puedes ejecutar:
```bash
docker-compose down
```