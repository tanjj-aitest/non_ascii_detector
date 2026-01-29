@echo off
REM ============================================================================
REM Simple Quick Build Script - For beginners
REM ============================================================================

echo.
echo ========================================
echo Non-ASCII Detector - Quick Build
echo ========================================
echo.

REM Check if PyInstaller is installed
echo [1/5] Checking PyInstaller...
python -c "import PyInstaller" 2>nul
if errorlevel 1 (
    echo PyInstaller not installed, installing...
    pip install pyinstaller
)

REM Clean old files
echo.
echo [2/5] Cleaning old files...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

REM Setup environment
echo.
echo [3/5] Setting up environment...
set "PYTHONPATH=%CD%"

REM Start building
echo.
echo [4/5] Building (this may take a few minutes)...
echo.
pyinstaller --clean --onefile ^
    --name="NonASCIIDetector" ^
    --paths=. ^
    --paths=config ^
    --paths=core ^
    --paths=detectors ^
    --paths=exporters ^
    --paths=utils ^
    --paths=ui ^
    --add-data="config.yaml;." ^
    --hidden-import=pandas ^
    --hidden-import=openpyxl ^
    --hidden-import=pyreadstat ^
    --hidden-import=yaml ^
    --hidden-import=numpy ^
    --hidden-import=numpy.core._methods ^
    --hidden-import=pandas._libs.tslibs ^
    --hidden-import=openpyxl.cell._writer ^
    --collect-all=pandas ^
    --collect-all=openpyxl ^
    --collect-all=pyreadstat ^
    --console ^
    ui\cli_interface.py

if errorlevel 1 (
    echo.
    echo [ERROR] Build failed!
    echo.
    echo Please try the following steps:
    echo 1. Ensure all dependencies are installed: pip install -r requirements.txt
    echo 2. Ensure PyInstaller is installed: pip install pyinstaller
    echo 3. Check the error messages above
    echo.
    pause
    exit /b 1
)

REM Complete
echo.
echo [5/5] Build completed!
echo.
echo ========================================
echo Success!
echo ========================================
echo.
echo Generated file: dist\NonASCIIDetector.exe
for %%A in (dist\NonASCIIDetector.exe) do echo File size: %%~zA bytes
echo.
echo Usage:
echo   1. Double-click to run NonASCIIDetector.exe
echo   2. Follow prompts to enter the directory to scan
echo.
echo Or use in command line:
echo   NonASCIIDetector.exe "C:\path\to\esub\package"
echo.
echo ========================================
echo.
pause
