
@echo off

echo Instalando dependencias do projeto...

python -m pip install --user -r requirements.txt

if errorlevel 1 (
    echo.
    echo Erro ao instalar as dependencias.
    pause
    exit /b 1
)

echo.
echo Instalacao concluida!
pause
