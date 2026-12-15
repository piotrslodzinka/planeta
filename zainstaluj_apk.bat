@echo off
rem Dwuklik = instalacja planeta_perspektywa.apk na telefonie przez Wi-Fi.
rem Pierwsze parowanie: zainstaluj_apk.bat -Paruj
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0zainstaluj_apk.ps1" %*
pause
