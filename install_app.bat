@echo off
chcp 65001 >nul
cd /d "%~dp0"
set DEST=%LOCALAPPDATA%\Programs\SecureTube
set SRC_DIR=dist\SecureTube\SecureTube.exe
set SRC_ONE=dist\SecureTube.exe
if not exist "%SRC_DIR%" if not exist "%SRC_ONE%" goto nobuild
taskkill /im SecureTube.exe /f >nul 2>nul
taskkill /im XXXtube.exe /f >nul 2>nul
if exist "%LOCALAPPDATA%\Programs\XXXtube" attrib -h -s "%LOCALAPPDATA%\Programs\XXXtube\_internal" >nul 2>nul
if exist "%LOCALAPPDATA%\Programs\XXXtube" rmdir /s /q "%LOCALAPPDATA%\Programs\XXXtube"
if exist "%DEST%" attrib -h -s "%DEST%\_internal" >nul 2>nul
if exist "%DEST%" rmdir /s /q "%DEST%"
mkdir "%DEST%"
if exist "%SRC_DIR%" xcopy /e /i /y /q "dist\SecureTube\*" "%DEST%\" >nul
if not exist "%SRC_DIR%" copy /y "%SRC_ONE%" "%DEST%\SecureTube.exe" >nul
attrib +h +s "%DEST%\_internal" >nul 2>nul
start "" /wait "%DEST%\SecureTube.exe" --make-shortcut
if errorlevel 1 goto noshortcut
echo Done: the app is in "%DEST%", with shortcuts on the Desktop and in the Start menu.
echo Your videos and settings are stored separately: %LOCALAPPDATA%\SecureTube (a hidden folder); updates do not touch them.
echo If XXXtube was installed previously, its data will be migrated automatically on first launch.
exit /b 0
:nobuild
echo Build the app first: build_exe.bat
exit /b 1
:noshortcut
echo The app is installed, but the shortcut could not be created. Create it in the app: Settings - Desktop shortcut.
exit /b 0
