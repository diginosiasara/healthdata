@echo off
setlocal
chcp 65001 >nul
title HealthData Intelligence - Servidor simulado
cd /d "%~dp0"

set PUERTO=8080
if not "%~1"=="" set PUERTO=%~1

set PYEXE=
where py >nul 2>nul && set PYEXE=py -3
if "%PYEXE%"=="" (
    where python >nul 2>nul && set PYEXE=python
)
if "%PYEXE%"=="" (
    echo [ERROR] No se encontro Python 3.8 o superior.
    echo Instalelo desde https://www.python.org/downloads/ y marque "Add Python to PATH".
    pause
    exit /b 1
)

if not exist "documentacion\00_informe_auditoria.md" (
    echo [AVISO] No se encuentra la carpeta documentacion\ junto a este archivo.
)

if not exist "database\db2_demo.sqlite" (
    echo Generando base demo ficticia ^(Db2 simulado^)...
    %PYEXE% backend\generators\datos_demo.py
)

echo.
echo  HealthData Intelligence - SERVIDOR SIMULADO
echo  Direccion: http://127.0.0.1:%PUERTO%/
echo  Cierre esta ventana o pulse Ctrl+C para detenerlo.
echo.

start "" "http://127.0.0.1:%PUERTO%/"
%PYEXE% servidor_simulado.py --port %PUERTO%

echo.
echo El servidor se ha detenido.
pause
endlocal
