@echo off
REM Este script automatiza el inicio de la aplicación Calendario de Licencias en Windows.

echo -------------------------------------------
echo INICIANDO APLICACION CALENDARIO DE LICENCIAS
echo -------------------------------------------

REM Cambia al directorio donde se encuentra este script para asegurar que las rutas funcionen.
cd /d "%~dp0"

REM Paso 1: Activar el entorno virtual de Python.
echo.
echo [Paso 1/3] Activando el entorno virtual...
call venv\Scripts\activate.bat

REM Paso 2: Instalar o actualizar las dependencias.
echo.
echo [Paso 2/3] Instalando/actualizando dependencias desde requirements.txt...
pip install -r requirements.txt

REM Paso 3: Iniciar la aplicación.
echo.
echo [Paso 3/3] Iniciando la aplicacion... (La ventana puede tardar unos segundos en aparecer)
python app.py

echo.
echo -------------------------------------------
echo La aplicacion se ha cerrado.
pause
