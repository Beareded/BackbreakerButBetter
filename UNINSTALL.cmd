@echo off
cd /d "%~dp0"
where py >nul 2>nul && (py -3 bbmods.py uninstall & goto :end)
where python >nul 2>nul && (python bbmods.py uninstall & goto :end)
echo Python 3 was not found. Install it from python.org, then run this again.
:end
echo.
pause
