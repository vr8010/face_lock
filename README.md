# 🔐 Face Lock – Secure Your Files with Face Recognition

Face Lock is a simple security tool that allows you to lock or unlock files, folders, and images using facial recognition.  
It uses computer vision to verify the user before granting access.

---

## 🚀 Features

- 🔒 Lock and unlock files or folders using face recognition
- 📷 Real-time webcam face detection
- 🧠 Secure authentication system
- ⚡ Fast and lightweight
- 🖥 Simple command-line interface
- 🛡 Prevent unauthorized access

---

## 🛠 Technologies Used

- Python
- OpenCV
- Face Recognition Library
- NumPy

These technologies are commonly used for building facial recognition systems and computer vision applications. :contentReference[oaicite:1]{index=1}

---

## 📂 Project Structure
```

face_lock
│
├── main.py
├── lock.py
├── unlock.py
├── dataset/
├── model/
├── requirements.txt
└── README.md

```
---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/vr8010/face_lock.git
cd face_lock
```
Install dependencies:
```
pip install -r requirements.txt
```
▶️ Usage

Run the application:
```
python main.py
```
Steps:

Register your face
Select file or folder
Lock it
Unlock using face authentication
📸 How It Works
Webcam captures the user's face.
Face recognition algorithm compares it with stored faces.
If the match is successful, access is granted.
Otherwise, the file or folder remains locked.

Face recognition systems typically compare facial features from live images with stored data to verify identity.

🔐 Security
Prevents unauthorized access
Only registered faces can unlock
Works locally (no cloud data sharing)
📌 Future Improvements
GUI interface
Multi-user support
Encryption for locked files
Face spoofing protection
🤝 Contributing

Pull requests are welcome.
If you find bugs or want to improve the project, feel free to open an issue.

📜 License

This project is open-source and available under the MIT License.

👨‍💻 Author

Vishal Rathod
```
GitHub: https://github.com/vr8010
```
