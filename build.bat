@echo off
REM ============================================================================
REM Non-ASCII Character Detector - Windows Build Script
REM ============================================================================
REM This script automates the process of building Windows executables
REM using PyInstaller.
REM
REM Usage:
REM   build.bat              - Build both versions
REM   build.bat cli          - Build CLI version only
REM   build.bat interactive  - Build interactive version only
REM   build.bat clean        - Clean build artifacts
REM ============================================================================

setlocal enabledelayedexpansion

echo.
echo ============================================================================
echo Non-ASCII Character Detector - Build Script
echo ============================================================================
echo.

REM Check if PyInstaller is installed
python -c "import PyInstaller" 2>nul
if errorlevel 1 (
    echo [ERROR] PyInstaller is not installed!
    echo.
    echo Installing PyInstaller...
    pip install pyinstaller
    if errorlevel 1 (
        echo [ERROR] Failed to install PyInstaller
        echo Please run: pip install pyinstaller
        pause
        exit /b 1
    )
)

REM Parse command line arguments
set BUILD_TYPE=%1
if "%BUILD_TYPE%"=="" set BUILD_TYPE=all

if /i "%BUILD_TYPE%"=="clean" goto :clean
if /i "%BUILD_TYPE%"=="cli" goto :build_cli
if /i "%BUILD_TYPE%"=="interactive" goto :build_interactive
if /i "%BUILD_TYPE%"=="all" goto :build_all

echo [ERROR] Invalid argument: %BUILD_TYPE%
echo Valid options: cli, interactive, all, clean
pause
exit /b 1

:build_all
echo [INFO] Building both CLI and Interactive versions...
echo.
call :build_cli
call :build_interactive
goto :success

:build_cli
echo ============================================================================
echo Building CLI Version (Command-line interface)
echo ============================================================================
echo.
echo [INFO] Setting environment...
set PYTHONPATH=%CD%
echo.
echo [INFO] Running PyInstaller for CLI version...
pyinstaller --clean build_cli.spec
if errorlevel 1 (
    echo [ERROR] Build failed for CLI version!
    echo.
    echo Please check:
    echo 1. All dependencies installed: pip install -r requirements.txt
    echo 2. PyInstaller installed: pip install pyinstaller
    echo 3. Error messages above
    echo.
    pause
    exit /b 1
)
echo.
echo [SUCCESS] CLI version built successfully!
echo Location: dist\NonASCIIDetector-CLI.exe
for %%A in (dist\NonASCIIDetector-CLI.exe) do echo Size: %%~zA bytes
echo.
if /i "%BUILD_TYPE%"=="cli" goto :success
goto :eof

:build_interactive
echo ============================================================================
echo Building Interactive Version (User-friendly interface)
echo ============================================================================
echo.
echo [INFO] Setting environment...
set PYTHONPATH=%CD%
echo.
echo [INFO] Running PyInstaller for Interactive version...
pyinstaller --clean build_interactive.spec
if errorlevel 1 (
    echo [ERROR] Build failed for Interactive version!
    echo.
    echo Please check:
    echo 1. All dependencies installed: pip install -r requirements.txt
    echo 2. PyInstaller installed: pip install pyinstaller
    echo 3. Error messages above
    echo.
    pause
    exit /b 1
)
echo.
echo [SUCCESS] Interactive version built successfully!
echo Location: dist\NonASCIIDetector-Interactive.exe
for %%A in (dist\NonASCIIDetector-Interactive.exe) do echo Size: %%~zA bytes
echo.
if /i "%BUILD_TYPE%"=="interactive" goto :success
goto :eof

:clean
echo ============================================================================
echo Cleaning Build Artifacts
echo ============================================================================
echo.
echo [INFO] Removing build directories...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist __pycache__ rmdir /s /q __pycache__
for /d /r . %%d in (__pycache__) do @if exist "%%d" rmdir /s /q "%%d"
echo.
echo [INFO] Removing spec build files...
if exist *.spec~ del /q *.spec~
echo.
echo [SUCCESS] Clean completed!
echo.
pause
exit /b 0

:success
echo.
echo ============================================================================
echo Build Completed Successfully!
echo ============================================================================
echo.
echo Generated files:
if exist dist\NonASCIIDetector-CLI.exe (
    echo   - dist\NonASCIIDetector-CLI.exe
    for %%A in (dist\NonASCIIDetector-CLI.exe) do echo     Size: %%~zA bytes
)
if exist dist\NonASCIIDetector-Interactive.exe (
    echo   - dist\NonASCIIDetector-Interactive.exe
    for %%A in (dist\NonASCIIDetector-Interactive.exe) do echo     Size: %%~zA bytes
)
echo.
echo Usage:
echo   CLI Version:
echo     NonASCIIDetector-CLI.exe "path\to\esub\package"
echo.
echo   Interactive Version:
echo     Double-click NonASCIIDetector-Interactive.exe
echo.
echo For more information, see PACKAGING_GUIDE.md
echo ============================================================================
echo.
pause
exit /b 0
