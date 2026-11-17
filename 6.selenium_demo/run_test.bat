@echo off
setlocal EnableExtensions

chcp 65001 > nul
cd /d "%~dp0"

set "PYTHONUTF8=1"
set "UV_CACHE_DIR=%~dp0.uv-cache"
set "UV_PYTHON_INSTALL_DIR=%~dp0.uv-python"
set "SE_CACHE_PATH=%~dp0.selenium-cache"
set "PROJECT_PYTHON=%~dp0.uv-python\cpython-3.12.13-windows-x86_64-none\python.exe"
set "VENV_PYTHON=%~dp0.venv\Scripts\python.exe"

echo ============================================================
echo Selenium Demo Test Runner
echo Project: %CD%
echo ============================================================

where uv > nul 2> nul
if %errorlevel%==0 (
    call :run_with_uv
    goto :finish
)

if exist "%VENV_PYTHON%" (
    echo [INFO] uv was not found. Using existing .venv.
    "%VENV_PYTHON%" run_test.py
    set "EXIT_CODE=%errorlevel%"
    goto :finish
)

set "PYTHON_CMD="
where py > nul 2> nul
if %errorlevel%==0 set "PYTHON_CMD=py"

if not defined PYTHON_CMD (
    where python > nul 2> nul
    if %errorlevel%==0 set "PYTHON_CMD=python"
)

if not defined PYTHON_CMD (
    echo [ERROR] No Python runtime was found.
    echo [HINT] Install uv, then run:
    echo        uv sync
    set "EXIT_CODE=1"
    goto :finish
)

echo [INFO] uv was not found. Using %PYTHON_CMD%.
%PYTHON_CMD% run_test.py
set "EXIT_CODE=%errorlevel%"
goto :finish

:run_with_uv
echo [INFO] uv detected.

if exist "%PROJECT_PYTHON%" (
    echo [INFO] Syncing dependencies with project-managed Python.
    uv sync --cache-dir "%UV_CACHE_DIR%" --python "%PROJECT_PYTHON%"
) else (
    echo [INFO] Syncing dependencies from pyproject.toml.
    uv sync --cache-dir "%UV_CACHE_DIR%"
)

if not %errorlevel%==0 (
    set "EXIT_CODE=%errorlevel%"
    echo [ERROR] Dependency sync failed.
    exit /b %EXIT_CODE%
)

echo [INFO] Running tests.
uv run --cache-dir "%UV_CACHE_DIR%" python run_test.py
set "EXIT_CODE=%errorlevel%"
exit /b %EXIT_CODE%

:finish
echo.
if "%EXIT_CODE%"=="0" (
    echo [OK] Test run finished successfully.
) else (
    echo [ERROR] Test run failed with exit code %EXIT_CODE%.
)
echo.
echo This window will stay open. Close it manually when you are done.
echo.
cmd /k
exit /b %EXIT_CODE%
