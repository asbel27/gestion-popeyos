@echo off
echo ========================================
echo   Creando Acceso Directo en el Escritorio
echo ========================================
echo.

REM Obtener la ruta del escritorio del usuario actual
set "ESCITORIO=%USERPROFILE%\Desktop"

REM Crear el acceso directo usando VBScript
echo Creando acceso directo...
echo Set oWS = WScript.CreateObject("WScript.Shell") > "%TEMP%\crear_access.vbs"
echo Set oLink = oWS.CreateShortcut("%ESCITORIO%\Sistema Popeyos.lnk") >> "%TEMP%\crear_access.vbs"
echo oLink.TargetPath = "%CD%\ejecutar.bat" >> "%TEMP%\crear_access.vbs"
echo oLink.WorkingDirectory = "%CD%" >> "%TEMP%\crear_access.vbs"
echo oLink.Description = "Sistema de Control de Popeyos" >> "%TEMP%\crear_access.vbs"
echo oLink.Save >> "%TEMP%\crear_access.vbs"

REM Ejecutar el script VBS para crear el acceso directo
cscript //B "%TEMP%\crear_access.vbs"

REM Limpiar archivo temporal
del "%TEMP%\crear_access.vbs"

echo.
echo ========================================
echo   ACCESO DIRECTO CREADO!
echo ========================================
echo.
echo Se ha creado un acceso directo en tu escritorio:
echo.
echo   [Sistema Popeyos]
echo.
echo Haz doble clic para ejecutar el programa.
echo.
pause
