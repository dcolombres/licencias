# Guía para Ejecutar la Aplicación con Docker

Esta guía te mostrará cómo ejecutar la aplicación de calendario de licencias en tu propia máquina utilizando Docker. No necesitas instalar Python ni ninguna otra dependencia manualmente.

## Requisitos Previos

El único requisito es tener **Docker Desktop** instalado en tu sistema. Docker funciona en Windows, macOS y Linux.

- **[Descargar Docker Desktop](https://www.docker.com/products/docker-desktop/)**

Asegúrate de que Docker Desktop se esté ejecutando antes de continuar.

## Instrucciones de Ejecución

Sigue estos pasos para poner en marcha la aplicación:

### Paso 1: Obtén el código fuente

Si aún no lo tienes, clona o descarga este proyecto en tu máquina.

### Paso 2: Abre una Terminal

Abre una ventana de terminal (o PowerShell en Windows) y navega hasta la carpeta raíz del proyecto, donde se encuentran los archivos `Dockerfile` y `docker-compose.yml`.

```bash
cd ruta/a/la/carpeta/lc
```

### Paso 3: Inicia la Aplicación

Ejecuta el siguiente comando. Este comando le dice a Docker que construya la imagen de la aplicación (si es la primera vez) y la inicie.

```bash
docker-compose up --build
```

La primera vez que ejecutes este comando, Docker descargará todo lo necesario. Este proceso puede tardar unos minutos. Las veces siguientes será mucho más rápido.

Verás un montón de texto en la terminal mientras el servidor se inicia.

### Paso 4: Accede a la Aplicación

Una vez que el proceso termine y el servidor esté en marcha, abre tu navegador web y ve a la siguiente dirección:

[**http://localhost:5000**](http://localhost:5000)

¡Y ya está! La aplicación debería estar funcionando en tu navegador.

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