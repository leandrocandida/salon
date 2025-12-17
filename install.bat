@echo off
chcp 65001 >nul
title Instalação - Tania Mara Cachos

echo ================================================
echo   INSTALAÇÃO - Tania Mara Cachos
echo   Sistema de Gestão de Salão de Beleza
echo ================================================
echo.

REM Verificar se Python está instalado
echo [1/5] Verificando Python...
python --version
if errorlevel 1 (
    echo.
    echo [ERRO] Python não está instalado!
    echo.
    echo Por favor, siga os passos:
    echo 1. Acesse https://www.python.org/downloads/
    echo 2. Baixe Python 3.8 ou superior
    echo 3. Durante a instalação, marque "Add Python to PATH"
    echo 4. Execute este script novamente
    echo.
    pause
    exit /b 1
)
echo [OK] Python instalado
echo.

REM Criar ambiente virtual
echo [2/5] Criando ambiente virtual...
if exist ".venv" (
    echo [INFO] Ambiente virtual já existe, pulando...
) else (
    python -m venv .venv
    if errorlevel 1 (
        echo [ERRO] Falha ao criar ambiente virtual
        pause
        exit /b 1
    )
    echo [OK] Ambiente virtual criado
)
echo.

REM Ativar ambiente virtual
echo [3/5] Ativando ambiente virtual...
call .venv\Scripts\activate.bat
echo [OK] Ambiente virtual ativado
echo.

REM Instalar dependências
echo [4/5] Instalando dependências...
pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERRO] Falha ao instalar dependências
    pause
    exit /b 1
)
echo [OK] Dependências instaladas
echo.

REM Criar banco de dados
echo [5/5] Configurando banco de dados...
python setup_db.py
if errorlevel 1 (
    echo [ERRO] Falha ao configurar banco de dados
    pause
    exit /b 1
)
echo [OK] Banco de dados configurado
echo.

echo ================================================
echo   INSTALAÇÃO CONCLUÍDA COM SUCESSO!
echo ================================================
echo.
echo Credenciais de acesso padrão:
echo   Usuário: admin
echo   Senha: secret123
echo.
echo Para iniciar o sistema:
echo   Execute o arquivo: start.bat
echo.
echo Ou digite: start.bat
echo ================================================
echo.

pause
