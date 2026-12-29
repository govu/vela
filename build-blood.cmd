@echo off
setlocal
cd /d "%~dp0native"
set "PATH=%USERPROFILE%\.blood\bin;C:\Program Files\LLVM\bin;%PATH%"
blood pkg fetch || exit /b 1
blood build -o ..\VelaBlood.exe || exit /b 1
blood test || exit /b 1
python ..\brand\embed.py || exit /b 1
