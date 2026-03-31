"""
Folder Lock Application with Face Recognition - Flask Web Version
A secure folder locking system using facial recognition for authentication
"""

from flask import Flask, render_template, request, jsonify, send_file, session
import cv2
import numpy as np
import pickle
import os
import shutil
import zipfile
from cryptography.fernet import Fernet
import base64
from datetime import datetime
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Configuration
FACE_DATA_FILE = "face_data.pkl"
KEY_FILE = "key.key"
UPLOAD_FOLDER = "uploads"
LOCKED_FOLDER = "locked_files"

# Create necessary directories
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(LOCKED_FOLDER, exist_ok=True)

# Load face cascade
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Helper Functions
def generate_key():
    """Generate encryption key if not exists"""
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, 'wb') as key_file:
            key_file.write(key)

def load_key():
    """Load encryption key from file"""
    generate_key()
    with open(KEY_FILE, 'rb') as key_file:
        return key_file.read()

def extract_face_features(face_img):
    """Extract features from face image"""
    face_img = cv2.resize(face_img, (100, 100))
    gray = cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)
    
    hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
    hist = cv2.normalize(hist, hist).flatten()
    
    small = cv2.resize(gray, (50, 50))
    pixels = small.flatten() / 255.0
    
    features = np.concatenate([hist, pixels])
    return features

def compare_faces(features1, features2, threshold=0.85):
    """Compare two face feature vectors"""
    correlation = np.corrcoef(features1, features2)[0, 1]
    return correlation > threshold

# Routes
@app.route('/')
def index():
    """Main page"""
    face_registered = os.path.exists(FACE_DATA_FILE)
    locked_files = [f for f in os.listdir(LOCKED_FOLDER) if f.endswith('.lock')]
    return render_template('index.html', face_registered=face_registered, locked_files=locked_files)

@app.route('/register_face', methods=['POST'])
def register_face():
    """Register face from uploaded image"""
    try:
        data = request.json
        image_data = data['image'].split(',')[1]
        image_bytes = base64.b64decode(image_data)
        
        nparr = np.frombuffer(image_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        if len(faces) == 0:
            return jsonify({'success': False, 'message': 'No face detected!'})
        
        if len(faces) > 1:
            return jsonify({'success': False, 'message': 'Multiple faces detected! Only one person should be visible.'})
        
        (x, y, w, h) = faces[0]
        face_img = frame[y:y+h, x:x+w]
        
        features = extract_face_features(face_img)
        
        # Store or append to existing features
        if 'face_samples' not in session:
            session['face_samples'] = []
        
        session['face_samples'].append(features.tolist())
        sample_count = len(session['face_samples'])
        
        if sample_count >= 3:
            # Average the features and save
            all_features = np.array(session['face_samples'])
            avg_features = np.mean(all_features, axis=0)
            
            with open(FACE_DATA_FILE, 'wb') as f:
                pickle.dump(avg_features, f)
            
            session.pop('face_samples', None)
            return jsonify({'success': True, 'message': 'Face registered successfully!', 'complete': True})
        else:
            return jsonify({'success': True, 'message': f'Sample {sample_count}/3 captured', 'complete': False})
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

@app.route('/verify_face', methods=['POST'])
def verify_face():
    """Verify face from uploaded image"""
    try:
        if not os.path.exists(FACE_DATA_FILE):
            return jsonify({'success': False, 'message': 'No face registered! Please register first.'})
        
        data = request.json
        image_data = data['image'].split(',')[1]
        image_bytes = base64.b64decode(image_data)
        
        nparr = np.frombuffer(image_bytes, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        if len(faces) == 0:
            return jsonify({'success': False, 'message': 'No face detected!'})
        
        (x, y, w, h) = faces[0]
        face_img = frame[y:y+h, x:x+w]
        
        current_features = extract_face_features(face_img)
        
        with open(FACE_DATA_FILE, 'rb') as f:
            registered_features = pickle.load(f)
        
        if compare_faces(registered_features, current_features):
            session['verified'] = True
            return jsonify({'success': True, 'message': 'Face verified successfully!'})
        else:
            return jsonify({'success': False, 'message': 'Face verification failed!'})
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

@app.route('/lock_folder', methods=['POST'])
def lock_folder():
    """Lock uploaded folder"""
    try:
        if 'folder' not in request.files:
            return jsonify({'success': False, 'message': 'No folder uploaded'})
        
        files = request.files.getlist('folder')
        if not files:
            return jsonify({'success': False, 'message': 'No files in folder'})
        
        # Create temporary folder
        folder_name = f"folder_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        temp_folder = os.path.join(UPLOAD_FOLDER, folder_name)
        os.makedirs(temp_folder, exist_ok=True)
        
        # Save uploaded files
        for file in files:
            if file.filename:
                filepath = os.path.join(temp_folder, file.filename)
                os.makedirs(os.path.dirname(filepath), exist_ok=True)
                file.save(filepath)
        
        # Create ZIP
        zip_path = os.path.join(UPLOAD_FOLDER, f"{folder_name}.zip")
        shutil.make_archive(zip_path.replace('.zip', ''), 'zip', temp_folder)
        
        # Encrypt
        key = load_key()
        fernet = Fernet(key)
        
        with open(zip_path, 'rb') as f:
            file_data = f.read()
        
        encrypted_data = fernet.encrypt(file_data)
        
        # Save as .lock file
        lock_path = os.path.join(LOCKED_FOLDER, f"{folder_name}.lock")
        with open(lock_path, 'wb') as f:
            f.write(encrypted_data)
        
        # Cleanup
        shutil.rmtree(temp_folder)
        os.remove(zip_path)
        
        return jsonify({'success': True, 'message': 'Folder locked successfully!', 'filename': f"{folder_name}.lock"})
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

@app.route('/unlock_folder', methods=['POST'])
def unlock_folder():
    """Unlock folder after verification"""
    try:
        if not session.get('verified'):
            return jsonify({'success': False, 'message': 'Face verification required!'})
        
        filename = request.json.get('filename')
        if not filename:
            return jsonify({'success': False, 'message': 'No file specified'})
        
        lock_path = os.path.join(LOCKED_FOLDER, filename)
        if not os.path.exists(lock_path):
            return jsonify({'success': False, 'message': 'File not found'})
        
        # Decrypt
        key = load_key()
        fernet = Fernet(key)
        
        with open(lock_path, 'rb') as f:
            encrypted_data = f.read()
        
        decrypted_data = fernet.decrypt(encrypted_data)
        
        # Save ZIP
        folder_name = filename.replace('.lock', '')
        zip_path = os.path.join(UPLOAD_FOLDER, f"{folder_name}.zip")
        
        with open(zip_path, 'wb') as f:
            f.write(decrypted_data)
        
        # Extract
        extract_path = os.path.join(UPLOAD_FOLDER, folder_name)
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_path)
        
        # Cleanup
        os.remove(zip_path)
        os.remove(lock_path)
        
        # Reset verification
        session.pop('verified', None)
        
        return jsonify({'success': True, 'message': 'Folder unlocked successfully!', 'folder': folder_name})
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

@app.route('/get_locked_files')
def get_locked_files():
    """Get list of locked files"""
    locked_files = [f for f in os.listdir(LOCKED_FOLDER) if f.endswith('.lock')]
    return jsonify({'files': locked_files})

@app.route('/download_folder/<folder_name>')
def download_folder(folder_name):
    """Download unlocked folder as ZIP"""
    try:
        folder_path = os.path.join(UPLOAD_FOLDER, folder_name)
        zip_path = os.path.join(UPLOAD_FOLDER, f"{folder_name}_download.zip")
        
        shutil.make_archive(zip_path.replace('.zip', ''), 'zip', folder_path)
        
        return send_file(zip_path, as_attachment=True, download_name=f"{folder_name}.zip")
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
