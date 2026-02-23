@echo off
REM Windows batch script to set up and build the React frontend

echo =========================================
echo AD-HTC Analyzer - Frontend Setup
echo =========================================
echo.

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed!
    echo.
    echo Please download and install Node.js from:
    echo https://nodejs.org/ (LTS version recommended)
    echo.
    echo Then run this script again.
    pause
    exit /b 1
)

echo Node.js version:
node --version
echo npm version:
npm --version
echo.

REM Change to frontend directory
cd frontend
echo Current directory: %cd%
echo.

REM Check if node_modules exists
if not exist node_modules (
    echo Installing dependencies...
    echo.
    call npm install
    if errorlevel 1 (
        echo ERROR: npm install failed!
        pause
        exit /b 1
    )
) else (
    echo node_modules already exists. Skipping install.
    echo To reinstall, delete the node_modules folder and run this script again.
)

echo.
echo Building frontend...
echo.
call npm run build
if errorlevel 1 (
    echo ERROR: Build failed!
    pause
    exit /b 1
)

echo.
echo =========================================
echo BUILD COMPLETE!
echo =========================================
echo.
echo The React frontend has been built successfully!
echo.
echo Next steps:
echo 1. Go back to the project root: cd ..
echo 2. Run your Flask app: python run.py
echo 3. Visit http://localhost:5000 in your browser
echo.
pause
