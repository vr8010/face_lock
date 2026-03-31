# Troubleshooting Guide - Folder Lock Application

## Camera Access Issues

### Error: "Cannot read properties of undefined (reading 'getUserMedia')"

This error means your browser doesn't support camera access or you're not using a secure connection.

**Solutions:**

1. **Use a Modern Browser**
   - ✅ Chrome (recommended)
   - ✅ Firefox
   - ✅ Edge
   - ✅ Opera
   - ❌ Internet Explorer (not supported)

2. **Access via Localhost**
   - Make sure you're accessing: `http://localhost:5000`
   - NOT: `http://127.0.0.1:5000` (some browsers block this)
   - NOT: `http://YOUR_IP:5000` (requires HTTPS)

3. **Enable HTTPS (for network access)**
   
   If you need to access from another device, use HTTPS:
   
   ```bash
   # Install pyOpenSSL
   pip install pyopenssl
   
   # Run with SSL
   python app_https.py
   ```

4. **Check Browser Permissions**
   - Click the lock/camera icon in the address bar
   - Allow camera access
   - Refresh the page

5. **Try Incognito/Private Mode**
   - Sometimes extensions block camera access
   - Try opening in incognito mode

### Error: "Permission denied"

**Solutions:**
- Click "Allow" when browser asks for camera permission
- Check browser settings: Settings > Privacy > Camera
- Make sure no other app is using the camera
- Restart your browser

### Error: "No camera found"

**Solutions:**
- Connect a webcam if using desktop
- Check if camera is enabled in Device Manager (Windows)
- Try a different USB port
- Restart your computer

### Error: "Camera is already in use"

**Solutions:**
- Close other apps using the camera (Zoom, Skype, Teams, etc.)
- Close other browser tabs with camera access
- Restart your browser

## Desktop Application Issues

### Error: "No module named 'cv2'"

**Solution:**
```bash
pip install opencv-python
```

### Error: "No module named 'face_recognition'"

This is expected! Use the simplified version instead:
```bash
python folder_lock_fixed.py
```

### Camera Window Not Opening

**Solutions:**
- Check if webcam is connected
- Try changing camera index in code:
  ```python
  video_capture = cv2.VideoCapture(1)  # Try 1, 2, 3...
  ```
- Update OpenCV:
  ```bash
  pip install --upgrade opencv-python
  ```

### Tkinter Errors

**Solutions:**
- Don't click buttons rapidly
- Wait for operations to complete
- Close camera windows before clicking other buttons
- Restart the application if it becomes unresponsive

## Web Application Issues

### Flask Not Starting

**Solution:**
```bash
pip install flask
python app.py
```

### Port Already in Use

**Solution:**
Change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use 5001 instead
```

### File Upload Not Working

**Solutions:**
- Check folder permissions
- Try smaller folders first
- Make sure you have disk space
- Check if `uploads/` and `locked_files/` directories exist

### Face Not Detected

**Solutions:**
- Ensure good lighting
- Face the camera directly
- Remove glasses or face coverings
- Move closer to the camera
- Try adjusting camera angle
- Wait a moment for camera to adjust

## Encryption/Decryption Issues

### Cannot Unlock Folder

**Possible causes:**
- Wrong face (verification failed)
- Missing `key.key` file
- Corrupted .lock file
- Different encryption key used

**Solutions:**
- Make sure you're using the same face that was registered
- Don't delete `key.key` file
- Keep backups of important data
- Try re-registering your face

### Lost Encryption Key

⚠️ **If you lose `key.key`, you CANNOT recover locked folders!**

**Prevention:**
- Backup `key.key` file regularly
- Store it in a secure location
- Consider using cloud backup
- Test unlock before locking important data

## Installation Issues

### Windows: "error: Microsoft Visual C++ 14.0 is required"

**Solution:**
Use the simplified version (no face_recognition library):
```bash
python folder_lock_fixed.py
```

Or install Visual C++ Build Tools:
1. Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Install "Desktop development with C++"
3. Restart terminal
4. Try installation again

### Linux: "ImportError: libGL.so.1"

**Solution:**
```bash
sudo apt-get update
sudo apt-get install libgl1-mesa-glx
```

### Mac: "No module named '_tkinter'"

**Solution:**
```bash
brew install python-tk
```

## Performance Issues

### Slow Face Recognition

**Solutions:**
- Use better lighting
- Reduce video resolution
- Close other applications
- Use a faster computer

### Large Folder Takes Long Time

**This is normal!**
- Compression and encryption take time
- Be patient with large folders
- Consider splitting into smaller folders

## Security Concerns

### Is My Data Safe?

✅ Yes, if you:
- Keep `key.key` secure
- Use strong face registration (3 samples)
- Don't share your encryption key
- Use HTTPS in production

❌ No, if you:
- Lose the encryption key
- Share your key.key file
- Use weak face samples
- Access over unsecured networks

## Getting Help

If none of these solutions work:

1. Check the error message carefully
2. Search for the specific error online
3. Make sure all dependencies are installed
4. Try the simplified version (`folder_lock_fixed.py`)
5. Check Python version (3.7+ required)

## Quick Fixes Checklist

- [ ] Using Chrome, Firefox, or Edge?
- [ ] Accessing via localhost?
- [ ] Camera permissions allowed?
- [ ] All dependencies installed?
- [ ] No other app using camera?
- [ ] Good lighting for face detection?
- [ ] `key.key` file exists?
- [ ] Enough disk space?
- [ ] Python 3.7 or higher?
- [ ] Latest pip version?

## Still Not Working?

Try the desktop version instead:
```bash
python folder_lock_fixed.py
```

It's more reliable and doesn't require browser camera access!
