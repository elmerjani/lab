@echo off
echo ========================================
echo   Travel AI Agent Setup
echo ========================================
echo.

echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo ========================================
echo Checking Ollama installation...
echo ========================================
where ollama >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo WARNING: Ollama is not installed!
    echo.
    echo Please install Ollama from: https://ollama.ai
    echo After installation, run: ollama pull llama3.2
    echo.
    pause
    exit /b 1
)

echo Ollama is installed!
echo.

echo Checking available Ollama models...
ollama list

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To run the agent: python app.py
echo.
pause
