@echo off
chcp 65001 >nul
set DEST=%LOCALAPPDATA%\Programs\SecureTube
taskkill /im SecureTube.exe /f >nul 2>nul
taskkill /im XXXtube.exe /f >nul 2>nul
if exist "%LOCALAPPDATA%\Programs\XXXtube" attrib -h -s "%LOCALAPPDATA%\Programs\XXXtube\_internal" >nul 2>nul
if exist "%LOCALAPPDATA%\Programs\XXXtube" rmdir /s /q "%LOCALAPPDATA%\Programs\XXXtube"
del /q "%USERPROFILE%\Desktop\XXXtube.lnk" >nul 2>nul
del /q "%APPDATA%\Microsoft\Windows\Start Menu\Programs\XXXtube.lnk" >nul 2>nul
if exist "%DEST%" attrib -h -s "%DEST%\_internal" >nul 2>nul
if exist "%DEST%" rmdir /s /q "%DEST%"
del /q "%USERPROFILE%\Desktop\SecureTube.lnk" >nul 2>nul
del /q "%APPDATA%\Microsoft\Windows\Start Menu\Programs\SecureTube.lnk" >nul 2>nul
echo The app and shortcuts have been removed. Videos and settings are kept in %LOCALAPPDATA%\SecureTube.
echo To remove them as well, delete that folder manually (it is hidden).
pause
