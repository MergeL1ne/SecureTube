@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo === SecureTube: setting up the environment ===
set PY=
where py >nul 2>nul && set PY=py -3
if not defined PY where python >nul 2>nul && set PY=python
if not defined PY goto nopython
if not exist .venv\Scripts\python.exe %PY% -m venv .venv
if errorlevel 1 goto fail
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements-build.txt
if errorlevel 1 goto fail
echo.
echo Done. Run without building: run.bat   Build EXE: build_exe.bat
exit /b 0
:nopython
echo Python 3.9-3.12 not found. Install it from python.org and check Add Python to PATH.
pause
exit /b 1
:fail
echo Failed to set up the environment. Check your internet connection: it is needed only for installation.
pause
exit /b 1
