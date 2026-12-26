@echo off
chcp 65001 >nul
cd /d "%~dp0"
set MODE=--onedir
if /i "%~1"=="onefile" set MODE=--onefile
if not exist .venv\Scripts\python.exe call install.bat
if errorlevel 1 exit /b 1
echo === Building SecureTube ===
echo Note: the built-in Chromium browser makes the app folder larger, about 300 MB. This is normal.
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
.venv\Scripts\python -m PyInstaller --noconfirm --clean --windowed %MODE% --name SecureTube --icon assets\securetube.ico --add-data "assets\securetube.ico;assets" --add-data "extensions;extensions" --exclude-module tkinter --exclude-module unittest main.py
if errorlevel 1 goto fail
echo.
echo === Installing and creating shortcuts ===
call install_app.bat
if errorlevel 1 goto fail
exit /b 0
:fail
echo Build failed. See the error above.
pause
exit /b 1
