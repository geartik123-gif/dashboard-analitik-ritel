@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe py -3.12 -m venv .venv
if not exist .venv\Scripts\python.exe python -m venv .venv
if not exist .venv\Scripts\python.exe goto gagal
.venv\Scripts\python.exe -m pip install -r requirements.txt || goto gagal
.venv\Scripts\python.exe -m streamlit run app.py
pause
exit /b
:gagal
echo Periksa instalasi Python 3.11 atau 3.12 dan koneksi internet.
pause
