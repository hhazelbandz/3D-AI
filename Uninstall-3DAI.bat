@echo off
del "%USERPROFILE%\Desktop\3DAI Studio.lnk" >nul 2>nul
del "%APPDATA%\Microsoft\Windows\Start Menu\Programs\3DAI Studio.lnk" >nul 2>nul
rmdir /s /q "%LOCALAPPDATA%\3DAI" >nul 2>nul
echo 3DAI Studio removed. Your saved projects (.3dai.json) and renders were not touched.
pause
