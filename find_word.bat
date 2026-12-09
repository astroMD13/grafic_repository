@echo off
title Procurador de Palavra
set /p ficheiro="Que ficheiro procura a palavra: "
set /p palavra="Que palavra procura: "
echo.
echo Analisando...
echo.
timeout /t 2 >nul
findstr /n /i "%palavra%" "%ficheiro%"
if %errorlevel% EQU 0 (
	color 0A
	echo.
	echo Palavra encontrada
) else (
	cls
	color 0C
	echo Palavra nao encontrada
)
pause
exit	