#!/bin/bash

# Este script automatiza el inicio de la aplicación Calendario de Licencias.

# Navega al directorio donde se encuentra este script.
# Esto asegura que todos los comandos se ejecuten en la ubicación correcta.
cd "$(dirname "$0")"

echo "-------------------------------------------"
echo "INICIANDO APLICACIÓN CALENDARIO DE LICENCIAS"
echo "-------------------------------------------"

# Paso 1: Activar el entorno virtual de Python.
echo -e "\n[Paso 1/3] Activando el entorno virtual..."
source venv/bin/activate

# Paso 2: Instalar o actualizar las dependencias.
# Esto asegura que siempre tengas las librerías necesarias.
echo -e "\n[Paso 2/3] Instalando/actualizando dependencias desde requirements.txt..."
pip install -r requirements.txt

# Paso 3: Iniciar la aplicación.
# La aplicación se abrirá en una ventana de escritorio.
echo -e "\n[Paso 3/3] Iniciando la aplicación... (La ventana puede tardar unos segundos en aparecer)"
python app.py

echo -e "\n-------------------------------------------"
echo "La aplicación se ha cerrado."
echo "Presiona la tecla Enter para cerrar esta ventana."
read
