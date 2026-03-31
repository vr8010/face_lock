"""
System Check Script - Diagnose issues with Folder Lock Application
"""

import sys
import platform

print("=" * 60)
print("Folder Lock Application - System Check")
print("=" * 60)
print()

# Check Python version
print(f"✓ Python Version: {sys.version}")
print(f"✓ Platform: {platform.system()} {platform.release()}")
print()

# Check required modules
print("Checking required modules...")
print("-" * 60)

modules = {
    'cv2': 'opencv-python',
    'numpy': 'numpy',
    'cryptography': 'cryptography',
    'flask': 'flask',
    'tkinter': 'tkinter (built-in)'
}

missing = []
for module, package in modules.items():
    try:
        __import__(module)
        print(f"✓ {module:15} - Installed")
    except ImportError:
        print(f"✗ {module:15} - MISSING (install: pip install {package})")
        missing.append(package)

print()

# Check camera
print("Checking camera access...")
print("-" * 60)
try:
    import cv2
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        print("✓ Camera detected and accessible")
        ret, frame = cap.read()
        if ret:
            print(f"✓ Camera resolution: {frame.shape[1]}x{frame.shape[0]}")
        cap.release()
    else:
        print("✗ Camera not accessible")
        print("  - Check if camera is connected")
        print("  - Close other apps using camera")
        print("  - Try different camera index")
except Exception as e:
    print(f"✗ Camera check failed: {e}")

print()

# Check face cascade
print("Checking face detection...")
print("-" * 60)
try:
    import cv2
    cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    if not cascade.empty():
        print("✓ Face detection cascade loaded")
    else:
        print("✗ Face detection cascade not found")
except Exception as e:
    print(f"✗ Face detection check failed: {e}")

print()

# Check file permissions
print("Checking file permissions...")
print("-" * 60)
import os

dirs_to_check = ['uploads', 'locked_files', 'templates']
for dir_name in dirs_to_check:
    if os.path.exists(dir_name):
        if os.access(dir_name, os.W_OK):
            print(f"✓ {dir_name:15} - Writable")
        else:
            print(f"✗ {dir_name:15} - NOT writable")
    else:
        print(f"⚠ {dir_name:15} - Does not exist (will be created)")

print()

# Summary
print("=" * 60)
print("SUMMARY")
print("=" * 60)

if missing:
    print("⚠ Missing modules detected!")
    print("\nInstall missing modules with:")
    print(f"pip install {' '.join([m for m in missing if 'built-in' not in m])}")
    print()
    print("Recommended: Use the simplified version")
    print("python folder_lock_fixed.py")
else:
    print("✓ All required modules are installed!")
    print()
    print("You can run:")
    print("  - Desktop version: python folder_lock_fixed.py")
    print("  - Web version: python app.py")

print()
print("For camera issues in web browser:")
print("  - Use Chrome, Firefox, or Edge")
print("  - Access via http://localhost:5000")
print("  - Allow camera permissions when prompted")
print()
print("See TROUBLESHOOTING.md for more help")
print("=" * 60)
