@echo off
setlocal
set "PROVA=import sys; sys.exit(sys.version_info < (3, 9))"
set "PYTHON=py -3"
%PYTHON% -c "%PROVA%" >nul 2>nul && goto avvia
set "PYTHON=python"
%PYTHON% -c "%PROVA%" >nul 2>nul && goto avvia
echo Errore: serve Python 3.9 o successivo e non l'ho trovato. 1>&2
echo Scaricalo da https://www.python.org/downloads/ , apri un terminale nuovo e riprova. 1>&2
exit /b 1

:avvia
%PYTHON% "%~dp0eco.py" %*
exit /b %errorlevel%
