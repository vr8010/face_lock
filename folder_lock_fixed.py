"""
Folder Lock Application with Face Recognition (Fixed Version)
A secure folder locking system using facial recognition for authentication
Uses OpenCV only - no complex dependencies!
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import numpy as np
import pickle
import os
import shutil
import zipfile
from cryptography.fernet import Fernet

class FolderLockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Folder Lock - Face Recognition")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        
        # File paths for storing data
        self.face_data_file = "face_data.pkl"
        self.key_file = "key.key"
        
        # Load face cascade for detection
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        # Setup UI
        self.setup_ui()
        
    def setup_ui(self):
        """Create the GUI layout"""
        # Title Label
        title_label = tk.Label(
            self.root, 
            text="Folder Lock System", 
            font=("Arial", 18, "bold"),
            fg="#2c3e50"
        )
        title_label.pack(pady=20)
        
        # Status Label
        self.status_label = tk.Label(
            self.root,
            text="Status: Ready",
            font=("Arial", 12),
            fg="#27ae60"
        )
        self.status_label.pack(pady=10)
        
        # Button Frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=20)
        
        # Register Face Button
        register_btn = tk.Button(
            button_frame,
            text="Register Face",
            command=self.register_face,
            width=20,
            height=2,
            bg="#3498db",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2"
        )
        register_btn.pack(pady=5)
        
        # Lock Folder Button
        lock_btn = tk.Button(
            button_frame,
            text="Lock Folder",
            command=self.lock_folder,
            width=20,
            height=2,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2"
        )
        lock_btn.pack(pady=5)
        
        # Unlock Folder Button
        unlock_btn = tk.Button(
            button_frame,
            text="Unlock Folder",
            command=self.unlock_folder,
            width=20,
            height=2,
            bg="#27ae60",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2"
        )
        unlock_btn.pack(pady=5)
        
    def update_status(self, message, color="#27ae60"):
        """Update status label with message and color"""
        try:
            self.status_label.config(text=f"Status: {message}", fg=color)
            self.root.update_idletasks()
        except:
            pass
        
    def generate_key(self):
        """Generate encryption key if not exists"""
        if not os.path.exists(self.key_file):
            key = Fernet.generate_key()
            with open(self.key_file, 'wb') as key_file:
                key_file.write(key)
        
    def load_key(self):
        """Load encryption key from file"""
        self.generate_key()
        with open(self.key_file, 'rb') as key_file:
            return key_file.read()
    
    def extract_face_features(self, face_img):
        """Extract features from face image using histogram"""
        # Resize to standard size
        face_img = cv2.resize(face_img, (100, 100))
        
        # Convert to grayscale
        gray = cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)
        
        # Apply histogram equalization
        gray = cv2.equalizeHist(gray)
        
        # Calculate histogram as feature vector
        hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
        hist = cv2.normalize(hist, hist).flatten()
        
        # Also use the raw pixel values (downsampled)
        small = cv2.resize(gray, (50, 50))
        pixels = small.flatten() / 255.0
        
        # Combine features
        features = np.concatenate([hist, pixels])
        
        return features
    
    def compare_faces(self, features1, features2, threshold=0.85):
        """Compare two face feature vectors"""
        # Calculate correlation coefficient
        correlation = np.corrcoef(features1, features2)[0, 1]
        
        return correlation > threshold
    
    def register_face(self):
        """Capture and register user's face"""
        video_capture = None
        try:
            self.update_status("Opening camera...", "#3498db")
            
            # Open webcam
            video_capture = cv2.VideoCapture(0)
            
            if not video_capture.isOpened():
                messagebox.showerror("Error", "Could not access webcam")
                self.update_status("Camera error", "#e74c3c")
                return
            
            messagebox.showinfo("Instructions", "Look at the camera and press SPACE to capture your face.\nPress ESC to cancel.\n\nYou'll need to capture 3 samples.")
            
            face_features = None
            captured_faces = []
            
            while True:
                ret, frame = video_capture.read()
                if not ret:
                    break
                
                # Detect faces
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
                
                # Draw rectangles around faces
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                    cv2.putText(frame, "Face Detected", (x, y-10), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                
                # Display instructions
                cv2.putText(frame, f"Captured: {len(captured_faces)}/3 - Press SPACE", (10, 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                cv2.putText(frame, "Press ESC to cancel", (10, 60),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                
                cv2.imshow('Register Face', frame)
                
                key = cv2.waitKey(1)
                
                # Space bar pressed - capture face
                if key == 32:
                    if len(faces) == 0:
                        cv2.putText(frame, "NO FACE DETECTED!", (10, 90),
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                        cv2.imshow('Register Face', frame)
                        cv2.waitKey(1000)
                        continue
                    
                    if len(faces) > 1:
                        cv2.putText(frame, "MULTIPLE FACES! Only one person.", (10, 90),
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
                        cv2.imshow('Register Face', frame)
                        cv2.waitKey(1000)
                        continue
                    
                    # Extract face region
                    (x, y, w, h) = faces[0]
                    face_img = frame[y:y+h, x:x+w]
                    
                    # Extract features
                    features = self.extract_face_features(face_img)
                    captured_faces.append(features)
                    
                    # Flash green to show capture
                    cv2.rectangle(frame, (0, 0), (frame.shape[1], frame.shape[0]), (0, 255, 0), 10)
                    cv2.putText(frame, f"CAPTURED {len(captured_faces)}/3!", (10, 90),
                               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)
                    cv2.imshow('Register Face', frame)
                    cv2.waitKey(500)
                    
                    # Capture 3 samples for better accuracy
                    if len(captured_faces) >= 3:
                        # Average the features
                        face_features = np.mean(captured_faces, axis=0)
                        break
                
                # ESC pressed - cancel
                elif key == 27:
                    break
            
            video_capture.release()
            cv2.destroyAllWindows()
            
            if face_features is not None:
                # Save face features
                with open(self.face_data_file, 'wb') as f:
                    pickle.dump(face_features, f)
                
                self.update_status("Face registered successfully!", "#27ae60")
                messagebox.showinfo("Success", "Face registered successfully!\n3 samples captured for accuracy.")
            else:
                self.update_status("Registration cancelled", "#e67e22")
                
        except Exception as e:
            if video_capture is not None:
                video_capture.release()
            cv2.destroyAllWindows()
            self.update_status("Error during registration", "#e74c3c")
            messagebox.showerror("Error", f"Registration failed: {str(e)}")
    
    def verify_face(self):
        """Verify face against registered face"""
        if not os.path.exists(self.face_data_file):
            messagebox.showerror("Error", "No face registered! Please register first.")
            return False
        
        video_capture = None
        try:
            self.update_status("Opening camera for verification...", "#3498db")
            
            # Load registered face
            with open(self.face_data_file, 'rb') as f:
                registered_features = pickle.load(f)
            
            # Open webcam
            video_capture = cv2.VideoCapture(0)
            
            if not video_capture.isOpened():
                messagebox.showerror("Error", "Could not access webcam")
                self.update_status("Camera error", "#e74c3c")
                return False
            
            messagebox.showinfo("Verification", "Look at the camera for face verification...")
            
            verified = False
            frame_count = 0
            max_frames = 150  # Try for about 5 seconds
            
            while frame_count < max_frames:
                ret, frame = video_capture.read()
                if not ret:
                    break
                
                # Detect faces
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
                
                # Draw rectangles and status
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                
                cv2.putText(frame, "Verifying... Please look at camera", (10, 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                
                cv2.imshow('Face Verification', frame)
                cv2.waitKey(1)
                
                # Try to verify if face detected
                if len(faces) > 0:
                    (x, y, w, h) = faces[0]
                    face_img = frame[y:y+h, x:x+w]
                    
                    # Extract features
                    current_features = self.extract_face_features(face_img)
                    
                    # Compare with registered face
                    if self.compare_faces(registered_features, current_features):
                        verified = True
                        break
                
                frame_count += 1
            
            video_capture.release()
            cv2.destroyAllWindows()
            
            if verified:
                self.update_status("Face verified!", "#27ae60")
                messagebox.showinfo("Success", "Face verified successfully!")
                return True
            else:
                self.update_status("Access denied!", "#e74c3c")
                messagebox.showerror("Access Denied", "Face verification failed!")
                return False
                
        except Exception as e:
            if video_capture is not None:
                video_capture.release()
            cv2.destroyAllWindows()
            self.update_status("Verification error", "#e74c3c")
            messagebox.showerror("Error", f"Verification failed: {str(e)}")
            return False
    
    def lock_folder(self):
        """Lock selected folder with encryption"""
        try:
            # Select folder to lock
            folder_path = filedialog.askdirectory(title="Select Folder to Lock", parent=self.root)
            
            if not folder_path:
                return
            
            self.update_status("Locking folder...", "#e74c3c")
            
            folder_name = os.path.basename(folder_path)
            parent_dir = os.path.dirname(folder_path)
            zip_path = os.path.join(parent_dir, f"{folder_name}.zip")
            lock_path = os.path.join(parent_dir, f"{folder_name}.lock")
            
            # Check if already locked
            if os.path.exists(lock_path):
                messagebox.showwarning("Already Locked", "This folder is already locked!")
                self.update_status("Folder already locked", "#e67e22")
                return
            
            # Step 1: Create ZIP file
            self.update_status("Creating ZIP archive...", "#e74c3c")
            shutil.make_archive(zip_path.replace('.zip', ''), 'zip', folder_path)
            
            # Step 2: Encrypt ZIP file
            self.update_status("Encrypting...", "#e74c3c")
            key = self.load_key()
            fernet = Fernet(key)
            
            with open(zip_path, 'rb') as file:
                file_data = file.read()
            
            encrypted_data = fernet.encrypt(file_data)
            
            # Step 3: Save as .lock file
            with open(lock_path, 'wb') as file:
                file.write(encrypted_data)
            
            # Step 4: Delete original folder and ZIP
            shutil.rmtree(folder_path)
            os.remove(zip_path)
            
            self.update_status("Folder locked successfully!", "#27ae60")
            messagebox.showinfo("Success", f"Folder locked successfully!\nLocked file: {lock_path}")
            
        except Exception as e:
            self.update_status("Lock failed", "#e74c3c")
            messagebox.showerror("Error", f"Failed to lock folder: {str(e)}")
    
    def unlock_folder(self):
        """Unlock folder after face verification"""
        # Verify face first
        if not self.verify_face():
            return
        
        try:
            # Select .lock file
            lock_path = filedialog.askopenfilename(
                title="Select Locked File",
                filetypes=[("Lock files", "*.lock"), ("All files", "*.*")],
                parent=self.root
            )
            
            if not lock_path:
                return
            
            self.update_status("Unlocking folder...", "#27ae60")
            
            folder_name = os.path.basename(lock_path).replace('.lock', '')
            parent_dir = os.path.dirname(lock_path)
            zip_path = os.path.join(parent_dir, f"{folder_name}.zip")
            extract_path = os.path.join(parent_dir, folder_name)
            
            # Step 1: Decrypt .lock file
            self.update_status("Decrypting...", "#27ae60")
            key = self.load_key()
            fernet = Fernet(key)
            
            with open(lock_path, 'rb') as file:
                encrypted_data = file.read()
            
            decrypted_data = fernet.decrypt(encrypted_data)
            
            # Step 2: Restore ZIP file
            with open(zip_path, 'wb') as file:
                file.write(decrypted_data)
            
            # Step 3: Extract folder
            self.update_status("Extracting files...", "#27ae60")
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(extract_path)
            
            # Step 4: Delete .lock and ZIP files
            os.remove(lock_path)
            os.remove(zip_path)
            
            self.update_status("Folder unlocked successfully!", "#27ae60")
            messagebox.showinfo("Success", f"Folder unlocked successfully!\nLocation: {extract_path}")
            
        except Exception as e:
            self.update_status("Unlock failed", "#e74c3c")
            messagebox.showerror("Error", f"Failed to unlock folder: {str(e)}")

def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = FolderLockApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
