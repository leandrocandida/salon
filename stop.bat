@echo off
chcp 65001 >nul
title Parar Servidor - Tania Mara Cachos

echo ================================================
echo   Parando Servidor - Tania Mara Cachos
echo ================================================
echo.

echo [INFO] Procurando processos do servidor...

REM Encontrar e matar processos Python rodando run.py
for /f "tokens=2" %%a in ('tasklist /FI "IMAGENAME eq python.exe" /FO LIST ^| find "PID:"') do (
    taskkill /F /PID %%a >nul 2>&1
)

for /f "tokens=2" %%a in ('tasklist /FI "IMAGENAME eq pythonw.exe" /FO LIST ^| find "PID:"') do (
    taskkill /F /PID %%a >nul 2>&1
)

echo [OK] Servidor parado
echo.
echo Você pode fechar esta janela.
echo.

timeout /t 3
