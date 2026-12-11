@echo off
cd /d "%~dp0"
echo ==========================================
echo          FreshCheck Lite Launcher
echo ==========================================
where py >nul 2>nul
if errorlevel 1 (
    echo Python launcher was not found.
    echo Install Python 3.11 or 3.12 from https://www.python.org/downloads/
    pause
    exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
    echo Creating project environment...
    py -3.12 -m venv .venv
    if errorlevel 1 py -3.11 -m venv .venv
)
if not exist ".venv\Scripts\python.exe" (
    echo Could not create the environment. Install Python 3.11 or 3.12.
    pause
    exit /b 1
)
echo Installing required packages...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo Package installation failed. Check your internet connection and Python version.
    pause
    exit /b 1
)
echo Starting FreshCheck Lite...
".venv\Scripts\python.exe" -m streamlit run app.py
pause
