@echo off
rem Runs install.py with Python 3 (no PowerShell execution-policy change needed).
rem Usage: install.cmd --category FRONTEND --preset core --project
setlocal
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 "%~dp0install.py" %*
) else (
  python "%~dp0install.py" %*
)
exit /b %errorlevel%
