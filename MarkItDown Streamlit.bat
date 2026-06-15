@echo off
setlocal

set "APP_DIR=%~dp0"
set "VENV_DIR=%APP_DIR%.venv"
cd /d "%APP_DIR%"

if not exist "%VENV_DIR%\Scripts\python.exe" (
    where py >nul 2>nul
    if not errorlevel 1 (
        py -3 -m venv "%VENV_DIR%"
    ) else (
        python -m venv "%VENV_DIR%"
    )
)

set "PYTHON=%VENV_DIR%\Scripts\python.exe"

"%PYTHON%" -c "import streamlit; from markitdown import MarkItDown" >nul 2>nul
if errorlevel 1 (
    echo Installing MarkItDown Streamlit dependencies...
    "%PYTHON%" -m pip install --upgrade pip
    if errorlevel 1 goto install_failed

    "%PYTHON%" -m pip install streamlit -e "%APP_DIR%packages\markitdown[all]"
    if errorlevel 1 goto install_failed
)

start "MarkItDown Streamlit" "%PYTHON%" -m streamlit run "%APP_DIR%streamlit_app.py" --server.port 8501
exit /b 0

:install_failed
echo.
echo Installation failed. Check your internet connection and Python 3 installation.
pause
exit /b 1
