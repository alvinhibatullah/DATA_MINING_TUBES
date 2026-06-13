@echo off
REM ============================================================
REM  Launcher Dashboard TUBES UAV
REM  Membuka 2 jendela: Streamlit (port 8501) + ngrok tunnel
REM ============================================================
cd /d "%~dp0"

echo Membuka jendela Streamlit...
start "Streamlit Dashboard" cmd /k ".venv\Scripts\python.exe -m streamlit run app.py"

echo Menunggu Streamlit siap (5 detik)...
timeout /t 5 /nobreak >nul

echo Membuka jendela ngrok...
start "ngrok Tunnel" cmd /k "ngrok http 8501"

pause
