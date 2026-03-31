# Folder Lock - Flask Web Application

A web-based folder locking system with face recognition authentication.

## Features

- 🌐 Web-based interface (access from any browser)
- 📸 Face registration via webcam
- 🔐 Secure folder locking with encryption
- 🔓 Face verification for unlocking
- 📱 Responsive design
- 🎨 Modern, beautiful UI

## Installation

1. Install dependencies:
```bash
pip install flask opencv-python cryptography numpy
```

Or use the requirements file:
```bash
pip install -r requirements_simple.txt
```

## Running the Application

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and go to:
```
http://localhost:5000
```

3. The application will be accessible from any device on your network at:
```
http://YOUR_IP_ADDRESS:5000
```

## How to Use

### 1. Register Your Face
- Click "Start Camera" button
- Look at the camera
- Click "Capture Face" button 3 times to capture samples
- Your face will be registered automatically

### 2. Lock a Folder
- Click "Click to select folder files"
- Select all files from the folder you want to lock
- Click "Lock Folder"
- The folder will be encrypted and saved as a .lock file

### 3. Unlock a Folder
- Click "Verify Face to Unlock"
- Look at the camera for verification
- Once verified, click "Unlock" next to the locked file
- The folder will be decrypted and restored

## Features Explained

### Face Registration
- Captures 3 face samples for better accuracy
- Uses OpenCV's Haar Cascade for face detection
- Stores face features securely

### Folder Locking
- Compresses folder into ZIP format
- Encrypts using Fernet (AES 128-bit)
- Saves as .lock file
- Original files are removed after locking

### Face Verification
- Real-time face verification via webcam
- Compares with registered face
- Must verify before unlocking

## Security

- **Encryption**: Fernet symmetric encryption (AES 128-bit)
- **Key Storage**: Encryption key stored in `key.key`
- **Face Data**: Face features stored in `face_data.pkl`
- **Session Management**: Flask sessions for verification state

## File Structure

```
face lock/
├── app.py                      # Flask application
├── templates/
│   └── index.html             # Web interface
├── uploads/                   # Temporary folder storage
├── locked_files/              # Encrypted .lock files
├── face_data.pkl             # Registered face data
└── key.key                   # Encryption key
```

## API Endpoints

- `GET /` - Main page
- `POST /register_face` - Register face from webcam
- `POST /verify_face` - Verify face for authentication
- `POST /lock_folder` - Lock uploaded folder
- `POST /unlock_folder` - Unlock encrypted folder
- `GET /get_locked_files` - Get list of locked files
- `GET /download_folder/<name>` - Download unlocked folder

## Browser Compatibility

- Chrome/Edge (recommended)
- Firefox
- Safari
- Opera

Note: Webcam access requires HTTPS in production or localhost for development.

## Advantages Over Desktop Version

✅ Access from any device with a browser
✅ No installation needed on client devices
✅ Modern, responsive UI
✅ Can be deployed to a server
✅ Multi-user support (with modifications)
✅ Cross-platform (Windows, Mac, Linux, Mobile)

## Production Deployment

For production use:

1. Set a strong secret key:
```python
app.secret_key = 'your-strong-secret-key-here'
```

2. Disable debug mode:
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

3. Use a production WSGI server (Gunicorn, uWSGI):
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

4. Set up HTTPS (required for webcam access):
- Use nginx as reverse proxy with SSL certificate
- Or use services like Let's Encrypt

## Troubleshooting

**Camera not working:**
- Allow camera permissions in browser
- Use HTTPS or localhost
- Check if camera is not used by another application

**Face not detected:**
- Ensure good lighting
- Face the camera directly
- Try adjusting camera angle

**Upload issues:**
- Check file permissions
- Ensure enough disk space
- Try smaller folders first

## Security Notes

⚠️ Keep `key.key` and `face_data.pkl` files secure
⚠️ Use HTTPS in production
⚠️ Set strong session secret key
⚠️ Implement user authentication for multi-user scenarios
⚠️ Regular backups recommended

## License

Free to use for personal and educational purposes.
