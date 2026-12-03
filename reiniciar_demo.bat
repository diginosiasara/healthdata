@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYEXE=
where py >nul 2>nul && set PYEXE=py -3
if "%PYEXE%"=="" where python >nul 2>nul && set PYEXE=python
if "%PYEXE%"=="" (
    echo [ERROR] No se encontro Python 3.8 o superior.
    pause
    exit /b 1
)
echo Se restauran los datos demo a su estado inicial (semilla fija).
%PYEXE% backend\generators\datos_demo.py
pause
