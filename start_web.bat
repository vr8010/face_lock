@echo off
echo ========================================
echo Folder Lock - Web Application
echo ========================================
echo.

echo Checking dependencies...
pip install flask opencv-python cryptography numpy

echo.
echo ========================================
echo Starting Flask Server...
echo ========================================
echo.
echo Open your browser and go to:
echo http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
