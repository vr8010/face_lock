# 🔒 Face Lock - Folder Security System

A secure folder locking application using facial recognition for authentication. Lock your folders with military-grade encryption and unlock them with your face!

## ✨ Features

- 🎯 **Face Recognition** - Secure authentication using facial recognition
- 🔐 **Strong Encryption** - AES 128-bit Fernet encryption
- 💻 **Desktop Application** - Standalone Tkinter GUI application
- 🌐 **Web Application** - Modern Flask web interface
- 📱 **Mobile Friendly** - Upload version works on any device
- 🚀 **Easy to Use** - Simple and intuitive interface

## 🎭 Three Versions Available

### 1. Desktop Application (Recommended for Windows)
```bash
python folder_lock_fixed.py
```
- Native Windows application
- Direct webcam access
- No browser required
- Most reliable option

### 2. Web Application (Webcam Version)
```bash
python app.py
```
- Modern web interface
- Real-time webcam capture
- Access from any device on network
- Requires modern browser (Chrome/Firefox/Edge)

### 3. Web Application (Upload Version)
```bash
python app_upload.py
```
- Works in ANY browser
- Upload photos instead of webcam
- Perfect for mobile devices
- No browser compatibility issues

## 📦 Installation

### Quick Install
```bash
# Install dependencies
pip install opencv-python cryptography numpy flask

# Or use requirements file
pip install -r requirements_simple.txt
```

### Detailed Installation

**Windows:**
```bash
# Run the installation script
install_simple.bat

# Or install manually
pip install opencv-python
pip install cryptography
pip install numpy
pip install flask
```

**Linux/Mac:**
```bash
pip install -r requirements_simple.txt
```

## 🚀 Quick Start

### Desktop Version
```bash
python folder_lock_fixed.py
```

### Web Version (Webcam)
```bash
python app.py
# Open http://localhost:5000
```

### Web Version (Upload)
```bash
python app_upload.py
# Open http://localhost:5000
```

## 📖 How to Use

### Step 1: Register Your Face
- **Desktop:** Click "Register Face" → Look at camera → Press SPACE 3 times
- **Web:** Click "Start Camera" → Capture 3 samples
- **Upload:** Take 3 selfies → Upload each one

### Step 2: Lock a Folder
- **Desktop:** Click "Lock Folder" → Select folder → Done!
- **Web:** Select folder files → Enter name → Click "Lock Folder"

### Step 3: Unlock a Folder
- **Desktop:** Click "Unlock Folder" → Verify face → Select .lock file
- **Web:** Upload face photo → Verify → Click "Unlock" on file

## 🔒 How It Works

### Locking Process
1. Folder is compressed into ZIP format
2. ZIP file is encrypted using Fernet (AES 128-bit)
3. Encrypted data saved as .lock file
4. Original folder and ZIP are deleted

### Unlocking Process
1. Face verification using registered face data
2. If verified, .lock file is decrypted
3. ZIP file is restored and extracted
4. Original folder is recreated
5. .lock file is deleted

## 🛡️ Security Features

- **Face Recognition:** OpenCV Haar Cascade + Feature Extraction
- **Encryption:** Fernet symmetric encryption (AES 128-bit)
- **Key Storage:** Secure key.key file
- **Face Data:** Encrypted face_data.pkl file
- **3-Sample Registration:** Better accuracy with multiple samples

## 📁 Project Structure

```
face_lock/
├── folder_lock_fixed.py       # Desktop application (recommended)
├── app.py                      # Web app with webcam
├── app_upload.py              # Web app with upload
├── templates/
│   ├── index.html             # Webcam interface
│   └── index_upload.html      # Upload interface
├── requirements_simple.txt    # Python dependencies
├── README.md                  # This file
├── TROUBLESHOOTING.md        # Help guide
└── check_system.py           # System diagnostic tool
```

## 🔧 Troubleshooting

### Camera Not Working?
```bash
# Run system check
python check_system.py

# Use upload version instead
python app_upload.py
```

### Installation Issues?
See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for detailed solutions.

### Common Issues:
- **Browser camera error:** Use Chrome/Firefox on localhost
- **No module error:** Run `pip install -r requirements_simple.txt`
- **Face not detected:** Ensure good lighting, face camera directly

## 📋 Requirements

- Python 3.7 or higher
- Webcam (for desktop/webcam versions)
- Modern browser (for web versions)
- Windows/Linux/Mac OS

## 🎯 Use Cases

- 🏠 Protect personal documents
- 💼 Secure work files
- 🎓 Lock study materials
- 📸 Protect photos/videos
- 💰 Secure financial documents
- 🔐 Any sensitive data

## ⚠️ Important Notes

- Keep `key.key` file safe - losing it means losing access to locked folders
- Keep `face_data.pkl` safe - needed for face verification
- Make backups of important data before locking
- Test with non-critical folders first
- Use good lighting for face registration

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📄 License

Free to use for personal and educational purposes.

## 🙏 Acknowledgments

- OpenCV for computer vision
- Cryptography library for encryption
- Flask for web framework
- Tkinter for GUI

## 📞 Support

Having issues? Check:
1. [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
2. Run `python check_system.py`
3. Try the upload version: `python app_upload.py`

## 🌟 Star this repo if you find it useful!

---

Made with ❤️ for secure file management
