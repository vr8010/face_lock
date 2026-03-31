@echo off
echo ========================================
echo Folder Lock App - Simple Installation
echo ========================================
echo.

echo Installing dependencies (OpenCV only)...
echo.

echo [1/3] Installing OpenCV...
pip install opencv-python

echo [2/3] Installing Cryptography...
pip install cryptography

echo [3/3] Installing NumPy...
pip install numpy

echo.
echo ========================================
echo Installation completed!
echo ========================================
echo.
echo Run the application with:
echo python folder_lock_app_simple.py
echo.
pause
