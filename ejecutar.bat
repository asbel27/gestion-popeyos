@echo off
echo ========================================
echo   Sistema de Control de Popeyos
echo ========================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en el PATH
    echo.
    echo Por favor, instala Python desde:
    echo https://www.python.org/downloads/
    echo.
    echo Asegurate de marcar "Add Python to PATH" durante la instalación
    echo.
    pause
    exit /b 1
)

echo Python encontrado. Ejecutando la interfaz...
echo.
python interfaz.py

echo.
echo La aplicacion se ha cerrado.
pause
