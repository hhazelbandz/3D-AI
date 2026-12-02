@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title Building 3DAI-Studio-Setup.exe
set "IX=%windir%\system32\iexpress.exe"
if not exist "%IX%" goto noix
if not exist "Install-3DAI.bat" goto nofiles
if not exist "3DAI_Studio.html" goto nofiles
set "OUT=%~dp03DAI-Studio-Setup.exe"
set "SED=%TEMP%\3dai_build.sed"
if exist "%OUT%" del "%OUT%"
> "%SED%" echo [Version]
>> "%SED%" echo Class=IEXPRESS
>> "%SED%" echo SEDVersion=3
>> "%SED%" echo [Options]
>> "%SED%" echo PackagePurpose=InstallApp
>> "%SED%" echo ShowInstallProgramWindow=1
>> "%SED%" echo HideExtractAnimation=1
>> "%SED%" echo UseLongFileName=1
>> "%SED%" echo InsideCompressed=0
>> "%SED%" echo CAB_FixedSize=0
>> "%SED%" echo CAB_ResvCodeSigning=0
>> "%SED%" echo RebootMode=N
>> "%SED%" echo InstallPrompt=%%InstallPrompt%%
>> "%SED%" echo DisplayLicense=%%DisplayLicense%%
>> "%SED%" echo FinishMessage=%%FinishMessage%%
>> "%SED%" echo TargetName=%%TargetName%%
>> "%SED%" echo FriendlyName=%%FriendlyName%%
>> "%SED%" echo AppLaunched=%%AppLaunched%%
>> "%SED%" echo PostInstallCmd=%%PostInstallCmd%%
>> "%SED%" echo AdminQuietInstCmd=%%AdminQuietInstCmd%%
>> "%SED%" echo UserQuietInstCmd=%%UserQuietInstCmd%%
>> "%SED%" echo SourceFiles=SourceFiles
>> "%SED%" echo [Strings]
>> "%SED%" echo InstallPrompt=Install 3DAI Studio on this PC? (works offline, no admin needed)
>> "%SED%" echo DisplayLicense=
>> "%SED%" echo FinishMessage=3DAI Studio is installed. Use the 3DAI Studio shortcut on your Desktop.
>> "%SED%" echo TargetName=%OUT%
>> "%SED%" echo FriendlyName=3DAI Studio Setup
>> "%SED%" echo AppLaunched=cmd /c Install-3DAI.bat /q
>> "%SED%" echo PostInstallCmd=^<None^>
>> "%SED%" echo AdminQuietInstCmd=
>> "%SED%" echo UserQuietInstCmd=
>> "%SED%" echo FILE0="Install-3DAI.bat"
>> "%SED%" echo FILE1="3DAI_Studio.html"
>> "%SED%" echo FILE2="icon.ico"
>> "%SED%" echo [SourceFiles]
>> "%SED%" echo SourceFiles0=%~dp0
>> "%SED%" echo [SourceFiles0]
>> "%SED%" echo %%FILE0%%=
>> "%SED%" echo %%FILE1%%=
>> "%SED%" echo %%FILE2%%=
start /wait "" "%IX%" /N /Q "%SED%"
del "%SED%" >nul 2>nul
if exist "%OUT%" goto ok
echo IExpress did not produce the EXE. Try right-click > Run as administrator.
pause
exit /b 1
:ok
echo.
echo Done: %OUT%
echo Copy 3DAI-Studio-Setup.exe to any PC. It installs fully offline.
pause
exit /b 0
:noix
echo iexpress.exe was not found. It ships with Windows 7 and later.
pause
exit /b 1
:nofiles
echo Keep Make-EXE.bat in the same folder as Install-3DAI.bat, 3DAI_Studio.html and icon.ico.
pause
exit /b 1
