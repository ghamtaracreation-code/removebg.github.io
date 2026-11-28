@echo off
TITLE Remove.bg Reconstruction Platform
COLOR 0B

echo ======================================================================
echo          REMOVE.BG FULL PLATFORM RECONSTRUCTION
echo          AI Background Removal Platform & REST API
echo ======================================================================
echo.

:: 1. Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.10+ from python.org and add to PATH.
    pause
    exit /b 1
)

:: 2. Check Node
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js is not installed or not in PATH!
    echo Please install Node.js from nodejs.org and add to PATH.
    pause
    exit /b 1
)

:: 3. Setup Python Backend Virtual Environment
if not exist "backend\venv\Scripts\python.exe" (
    echo [INFO] Creating Python virtual environment in backend\venv...
    python -m venv backend\venv
    echo [INFO] Installing backend dependencies...
    backend\venv\Scripts\pip install --upgrade pip
    backend\venv\Scripts\pip install fastapi "uvicorn[standard]" rembg "rembg[cpu]" pillow python-multipart aiofiles requests numpy opencv-python-headless
)

:: 4. Setup Frontend Dependencies
if not exist "frontend\node_modules" (
    echo [INFO] Installing frontend dependencies...
    cd frontend
    call npm install
    cd ..
)

echo.
echo ======================================================================
echo [INFO] Starting Backend Server (FastAPI + AI Engine on port 8000)...
echo ======================================================================
start "Remove.bg Backend Server" cmd /k "backend\venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend --reload"

timeout /t 2 /nobreak >nul

echo ======================================================================
echo [INFO] Starting Frontend Dev Server (Vite on port 5173)...
echo ======================================================================
start "Remove.bg Frontend Server" cmd /k "cd frontend && npm run dev"

timeout /t 3 /nobreak >nul

echo.
echo ======================================================================
echo [SUCCESS] Both servers are launching!
echo  - Frontend: http://localhost:5173
echo  - Backend:  http://localhost:8000
echo  - API Docs: http://localhost:8000/docs
echo ======================================================================
echo.
echo Opening browser to http://localhost:5173...
start http://localhost:5173

pause

