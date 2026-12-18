@echo off
rem Builds dist\RizeliKebap\RizeliKebap.exe on Windows. Needs Python 3.11+ from python.org (tick "Add to PATH").
rem Run from the project folder:  packaging\windows\build.bat
cd /d "%~dp0\..\.."
python -m venv .winvenv || goto :err
call .winvenv\Scripts\activate.bat || goto :err
python -m pip install --upgrade pip pyinstaller PyQt6 || goto :err
python -c "from PyQt6.QtGui import QImage; QImage('rizelikebap/skin.png').copy(8,8,8,8).scaled(256,256).save('packaging/windows/icon.ico')"
pyinstaller --noconfirm --windowed --name RizeliKebap --icon packaging\windows\icon.ico ^
  --add-data "rizelikebap\skin.png;rizelikebap" --add-data "rizelikebap\assets;rizelikebap\assets" main.py || goto :err
echo.
echo Done: dist\RizeliKebap\RizeliKebap.exe  (zip the whole dist\RizeliKebap folder and send it)
pause
exit /b 0
:err
echo Build failed.
pause
exit /b 1
