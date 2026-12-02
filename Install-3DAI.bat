@echo off
setlocal EnableExtensions EnableDelayedExpansion
set "Q=0"
if /i "%~1"=="/q" set "Q=1"
title Installing 3DAI Studio
set "SRC=%~dp0"
set "APP=%LOCALAPPDATA%\3DAI"
if not exist "%SRC%3DAI_Studio.html" goto nofile
if not exist "%APP%" mkdir "%APP%"
copy /y "%SRC%3DAI_Studio.html" "%APP%\index.html" >nul
if errorlevel 1 goto copyfail
copy /y "%SRC%icon.ico" "%APP%\icon.ico" >nul

set "BROWSER="
for %%P in ("%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe" "%ProgramFiles%\Google\Chrome\Application\chrome.exe" "%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe" "%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe" "%ProgramFiles%\Microsoft\Edge\Application\msedge.exe") do if not defined BROWSER if exist %%P set "BROWSER=%%~P"

set "URL=%APP:\=/%"
set "URL=!URL: =%%20!"
set "TGT=%APP%\index.html"
set "ARGS="
if defined BROWSER set "TGT=!BROWSER!"
if defined BROWSER set "ARGS=--app=file:///!URL!/index.html"

set "VBS=%TEMP%\mk3dai.vbs"
> "%VBS%" echo Set w = CreateObject("WScript.Shell")
>> "%VBS%" echo For Each d In Array(w.SpecialFolders("Desktop"), w.SpecialFolders("Programs"))
>> "%VBS%" echo Set l = w.CreateShortcut(d ^& "\3DAI Studio.lnk")
>> "%VBS%" echo l.TargetPath = "!TGT!"
>> "%VBS%" echo l.Arguments = "!ARGS!"
>> "%VBS%" echo l.WorkingDirectory = "%APP%"
>> "%VBS%" echo l.IconLocation = "%APP%\icon.ico"
>> "%VBS%" echo l.Save
>> "%VBS%" echo Next
cscript //nologo "%VBS%"
del "%VBS%" >nul 2>nul

if "%Q%"=="1" goto skipmsg
echo.
echo 3DAI Studio installed (offline - nothing was downloaded).
if defined BROWSER echo Window engine: !BROWSER!
if not defined BROWSER echo No Chrome or Edge found - it will open in your default browser.
echo A "3DAI Studio" shortcut is on your Desktop and Start Menu.
echo.
:skipmsg
start "" "!TGT!" !ARGS!
if "%Q%"=="0" pause
exit /b 0

:nofile
echo ERROR: 3DAI_Studio.html must be in the same folder as this installer.
echo Extract the whole ZIP first. Do not run the installer from inside the ZIP.
if "%Q%"=="0" pause
exit /b 1

:copyfail
echo ERROR: could not copy files to "%APP%".
if "%Q%"=="1" mshta "javascript:alert('3DAI install failed: could not copy files.');close()"
if "%Q%"=="0" pause
exit /b 1
