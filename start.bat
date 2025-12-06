@echo off
setlocal

cd /d "%~dp0"

echo [1/5] Verificando Python...
py -3.13 -c "import sys" >nul 2>&1
if %errorlevel% neq 0 (
    echo Python 3.13 no encontrado. Descargando...
    powershell -Command "Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.13.5/python-3.13.5-amd64.exe' -OutFile 'python_installer.exe'"
    echo Instalando Python...
    start /wait python_installer.exe /quiet InstallAllUsers=1 PrependPath=1
    del python_installer.exe
    echo Python instalado.
) else (
    echo Python 3.13 ya existe.
)

echo [2/5] Verificando entorno virtual...
if not exist venv (
    echo Creando entorno virtual...
    py -3.13 -m venv venv
)

echo [3/5] Instalando dependencias...
call venv\Scripts\activate.bat
pip install -r requirements.txt

echo [4/5] Iniciando aplicacion...
start "Licencias" /B pythonw app.py

echo [5/5] La aplicacion esta en http://localhost:5000
pause
endlocal
