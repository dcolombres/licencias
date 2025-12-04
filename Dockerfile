# Usa una imagen base oficial de Python.
# python:3.8-slim es una versión ligera, ideal para producción.
FROM python:3.8-slim

# Establece el directorio de trabajo dentro del contenedor en /app
WORKDIR /app

# Copia el archivo de dependencias primero.
# Esto aprovecha el sistema de caché de Docker. La capa solo se reconstruirá si requirements.txt cambia.
COPY requirements.txt .

# Instala las dependencias del proyecto.
# --no-cache-dir asegura que no se almacene caché, manteniendo la imagen más pequeña.
RUN pip install --no-cache-dir -r requirements.txt

# Copia el resto del código de la aplicación al directorio de trabajo.
COPY . .

# Expone el puerto 8000. Gunicorn se ejecutará en este puerto,
# y necesitaremos mapearlo desde el host.
EXPOSE 8000

# Comando para ejecutar la aplicación.
# Usa Gunicorn, un servidor WSGI de producción.
# --workers 2: Inicia 2 procesos para manejar las peticiones.
# --bind 0.0.0.0:8000: Escucha en todas las interfaces de red en el puerto 8000.
# app:app: Le dice a Gunicorn que busque el objeto 'app' en el archivo 'app.py'.
CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:8000", "app:app"]
