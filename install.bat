@echo off
echo ========================================
echo Folder Lock App - Installation Script
echo ========================================
echo.

echo Installing dependencies...
echo.

echo [1/5] Installing OpenCV...
pip install opencv-python
if %errorlevel% neq 0 (
    echo ERROR: Failed to install opencv-python
    pause
    exit /b 1
)

echo [2/5] Installing Cryptography...
pip install cryptography
if %errorlevel% neq 0 (
    echo ERROR: Failed to install cryptography
    pause
    exit /b 1
)

echo [3/5] Installing NumPy...
pip install numpy
if %errorlevel% neq 0 (
    echo ERROR: Failed to install numpy
    pause
    exit /b 1
)

echo [4/5] Installing CMake...
pip install cmake
if %errorlevel% neq 0 (
    echo WARNING: CMake installation failed, continuing...
)

echo [5/5] Installing Face Recognition (this may take a while)...
pip install face-recognition
if %errorlevel% neq 0 (
    echo.
    echo ========================================
    echo ERROR: Face Recognition installation failed!
    echo ========================================
    echo.
    echo Please try one of these solutions:
    echo.
    echo 1. Install Visual C++ Build Tools from:
    echo    https://visualstudio.microsoft.com/visual-cpp-build-tools/
    echo.
    echo 2. Or use Anaconda:
    echo    conda install -c conda-forge dlib
    echo    conda install -c conda-forge face_recognition
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Installation completed successfully!
echo ========================================
echo.
echo You can now run the application with:
echo python folder_lock_app.py
echo.
pause
