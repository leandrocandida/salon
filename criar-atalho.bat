@echo off
chcp 65001 >nul
title Criar Atalho - Tania Mara Cachos

echo ================================================
echo   Criar Atalho na Área de Trabalho
echo   Tania Mara Cachos
echo ================================================
echo.

set SCRIPT="%TEMP%\CreateShortcut.vbs"
set DESKTOP=%USERPROFILE%\Desktop
set CURRENT_DIR=%~dp0

echo [INFO] Criando atalho...

REM Criar script VBS para criar atalho
echo Set oWS = WScript.CreateObject("WScript.Shell") > %SCRIPT%
echo sLinkFile = "%DESKTOP%\Tania Mara Cachos.lnk" >> %SCRIPT%
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> %SCRIPT%
echo oLink.TargetPath = "%CURRENT_DIR%start.bat" >> %SCRIPT%
echo oLink.WorkingDirectory = "%CURRENT_DIR%" >> %SCRIPT%
echo oLink.Description = "Sistema de Gestão - Tania Mara Cachos" >> %SCRIPT%
echo oLink.IconLocation = "%SystemRoot%\System32\SHELL32.dll,165" >> %SCRIPT%
echo oLink.Save >> %SCRIPT%

REM Executar script VBS
cscript //nologo %SCRIPT%
del %SCRIPT%

echo [OK] Atalho criado na área de trabalho
echo.
echo Você pode iniciar o sistema clicando no atalho:
echo "Tania Mara Cachos"
echo.

pause
