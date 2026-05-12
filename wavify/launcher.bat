@echo off
title Wavify
chcp 65001 >nul
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python no encontrado. Descargalo en python.org
    pause & exit /b 1
)
echo Instalando dependencias...
python -m pip install --quiet --upgrade -r requirements.txt
echo Iniciando Wavify...
python main.py
pause
