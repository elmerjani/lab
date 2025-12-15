@echo off
echo ========================================
echo   Starting Travel AI Agent
echo ========================================
echo.

REM Check if Ollama is running
ollama list >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo Starting Ollama server...
    start "Ollama Server" ollama serve
    timeout /t 3 /nobreak >nul
)

echo Starting Travel AI Agent...
echo.
python app.py

pause
