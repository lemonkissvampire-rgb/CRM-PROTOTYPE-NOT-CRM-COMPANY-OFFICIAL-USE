@echo off
echo ========================================
echo Starting CRM Application Servers
echo ========================================
echo.
echo Starting Web Server on http://localhost:8080
echo Starting AI Server on http://localhost:8001
echo.
echo Press Ctrl+C to stop both servers
echo ========================================
echo.

REM Start both servers in the same window
start /B python -m http.server 8080
start /B python ai_server.py

echo.
echo ========================================
echo Servers are running!
echo ========================================
echo Web Application: http://localhost:8080
echo AI Backend: http://localhost:8001
echo.
echo Open your browser and go to:
echo http://localhost:8080
echo.
echo Press any key to stop servers...
pause >nul

REM Kill Python processes when user presses a key
taskkill /F /IM python.exe >nul 2>&1
echo.
echo Servers stopped.
pause
