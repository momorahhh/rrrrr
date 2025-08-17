@echo off
title Railway Advanced AI System Launcher
color 0A

echo.
echo ================================================
echo       🚀 RAILWAY ADVANCED AI SYSTEM 🚀
echo ================================================
echo.
echo 🧠 Model: Ollama Dolphin Llama3 (Uncensored)
echo 🔥 Features:
echo    • CMD-Style Terminal Interface
echo    • KeyGen Authentication System  
echo    • Python Code Execution Sandbox
echo    • Unrestricted AI Chat (No Filters)
echo    • Automatic Ollama Management
echo    • Multiple Personality Modes
echo    • Document Processing Support
echo    • FAISS Knowledge Base
echo.
echo ================================================

:: Check if Python is installed
echo [1/5] 🔍 Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found! Please install Python 3.8+ first.
    pause
    exit /b 1
)

for /f "tokens=2" %%a in ('python --version 2^>^&1') do set PYTHON_VERSION=%%a
echo ✅ Python %PYTHON_VERSION% detected!
echo.

:: Install/update dependencies if needed
echo [2/5] 📦 Installing/updating dependencies...
pip install -q flask flask-cors flask-session numpy pandas sentence-transformers faiss-cpu PyPDF2 python-docx requests
if %errorlevel% neq 0 (
    echo ⚠️  Some packages may have failed to install, but continuing...
)
echo ✅ Dependencies ready!
echo.

:: Check and install Ollama if needed
echo [3/5] 🤖 Checking Ollama installation...
ollama --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  Ollama not found, downloading and installing...
    echo This will take a few minutes, please wait...
    
    powershell -WindowStyle Hidden -Command "& {try { Invoke-WebRequest -Uri 'https://ollama.ai/install.ps1' -OutFile 'ollama_install.ps1'; & .\ollama_install.ps1; Remove-Item 'ollama_install.ps1' -Force } catch { Write-Host 'Failed to auto-install Ollama' }}"
    
    :: Add Ollama to PATH for current session
    set "PATH=%PATH%;%USERPROFILE%\AppData\Local\Programs\Ollama"
    
    :: Verify installation
    ollama --version >nul 2>&1
    if %errorlevel% neq 0 (
        echo ❌ Failed to install Ollama automatically.
        echo Please install Ollama manually from https://ollama.ai
        echo The system will continue but may have limited AI functionality.
        timeout /t 3 /nobreak >nul
    ) else (
        echo ✅ Ollama installed successfully!
    )
) else (
    echo ✅ Ollama already installed!
)
echo.

:: Start Ollama server in background
echo [4/5] 🚀 Starting Ollama server in background...
taskkill /f /im ollama.exe >nul 2>&1
start /B /MIN "Ollama Server" cmd /c "ollama serve >nul 2>&1"

echo Waiting for Ollama server to initialize...
timeout /t 5 /nobreak >nul

:: Pull Dolphin Llama3 model in background
echo 🐬 Ensuring Dolphin Llama3 model is available...
echo (This may take several minutes on first run)
start /B /MIN "Dolphin Download" cmd /c "ollama pull dolphin-llama3 >nul 2>&1"

echo ✅ Ollama processes started in background!
timeout /t 3 /nobreak >nul
echo.

:: Clear screen for clean startup
cls
echo ================================================
echo       🚀 RAILWAY AI SYSTEM READY 🚀
echo ================================================
echo.
echo [5/5] 🔧 Starting Railway Advanced AI System...
echo.
echo 📊 System Status:
echo    • Python: %PYTHON_VERSION%
echo    • AI Model: Dolphin Llama3 (Downloading...)
echo    • Ollama: Running in background
echo    • Authentication: Railway KeyGen + Demo Keys
echo    • Port: 8000
echo.
echo 📡 Web Interface: http://localhost:8000
echo.
echo 🔑 Authentication:
echo    • Railway KeyGen API ONLY
echo    • No demo keys - use real generated keys
echo    • All keys validated through Railway API
echo.
echo ⚡ Railway KeyGen API: INTEGRATED
echo 💡 Press Ctrl+C to stop the server
echo.
echo ================================================
echo.

:: Launch the AI system
python app.py

echo.
echo 🛑 Railway AI System has stopped.
echo 🧹 Cleaning up background processes...
taskkill /f /im ollama.exe >nul 2>&1
echo ✅ Cleanup complete.
echo.
echo 👋 Thank you for using Railway Advanced AI!
pause
