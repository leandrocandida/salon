@echo off
chcp 65001 >nul
title Tania Mara Cachos - Sistema de Gestão

echo ================================================
echo   Tania Mara Cachos - Sistema de Gestão
echo ================================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python não encontrado!
    echo Por favor, instale o Python 3.8 ou superior de python.org
    pause
    exit /b 1
)

echo [OK] Python encontrado
echo.

REM Verificar se o ambiente virtual existe
if not exist ".venv" (
    echo [INFO] Criando ambiente virtual...
    python -m venv .venv
    if errorlevel 1 (
        echo [ERRO] Falha ao criar ambiente virtual
        pause
        exit /b 1
    )
    echo [OK] Ambiente virtual criado
    echo.
)

REM Ativar ambiente virtual
echo [INFO] Ativando ambiente virtual...
call .venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERRO] Falha ao ativar ambiente virtual
    pause
    exit /b 1
)

echo [OK] Ambiente virtual ativado
echo.

REM Verificar se as dependências estão instaladas
pip show flask >nul 2>&1
if errorlevel 1 (
    echo [INFO] Instalando dependências...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERRO] Falha ao instalar dependências
        pause
        exit /b 1
    )
    echo [OK] Dependências instaladas
    echo.
)

REM Verificar se o banco de dados existe
if not exist "app.db" (
    echo [INFO] Banco de dados não encontrado. Criando...
    python setup_db.py
    if errorlevel 1 (
        echo [ERRO] Falha ao criar banco de dados
        pause
        exit /b 1
    )
    echo [OK] Banco de dados criado
    echo.
    echo ================================================
    echo   CREDENCIAIS DE ACESSO
    echo ================================================
    echo   Usuário: admin
    echo   Senha: secret123
    echo ================================================
    echo.
)

REM Iniciar o servidor
echo [INFO] Iniciando servidor...
echo.
echo ================================================
echo   SERVIDOR INICIADO COM SUCESSO!
echo ================================================
echo.
echo   Acesse o sistema em seu navegador:
echo   http://localhost:5000
echo.
echo   Pressione Ctrl+C para parar o servidor
echo ================================================
echo.

python run.py

pause
