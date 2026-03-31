"""
Folder Lock Application with Face Recognition
A secure folder locking system using facial recognition for authentication
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import face_recognition
import pickle
import os
import shutil
import zipfile
from cryptography.fernet import Fernet
from pathlib import Path

class FolderLockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Folder Lock - Face Recognition")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        
        # File paths for storing data
        self.face_data_file = "face_data.pkl"
        self.key_file = "key.key"
        self.locked_folder_path = None
        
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
        self.status_label.config(text=f"Status: {message}", fg=color)
        self.root.update()
        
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
    
    def register_face(self):
        """Capture and register user's face"""
        self.update_status("Opening camera...", "#3498db")
        
        try:
            # Open webcam
            video_capture = cv2.VideoCapture(0)
            
            if not video_capture.isOpened():
                raise Exception("Could not access webcam")
            
            self.update_status("Look at camera and press SPACE", "#3498db")
            face_encoding = None
            
            while True:
                ret, frame = video_capture.read()
                if not ret:
                    break
                
                # Display frame
                cv2.imshow('Register Face - Press SPACE to capture, ESC to cancel', frame)
                
                key = cv2.waitKey(1)
                
                # Space bar pressed - capture face
                if key == 32:
                    # Find faces in frame
                    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    face_locations = face_recognition.face_locations(rgb_frame)
                    
                    if len(face_locations) == 0:
                        messagebox.showwarning("No Face", "No face detected! Try again.")
                        continue
                    
                    if len(face_locations) > 1:
                        messagebox.showwarning("Multiple Faces", "Multiple faces detected! Only one person should be visible.")
                        continue
                    
                    # Get face encoding
                    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
                    face_encoding = face_encodings[0]
                    break
                
                # ESC pressed - cancel
                elif key == 27:
                    break
            
            video_capture.release()
            cv2.destroyAllWindows()
            
            if face_encoding is not None:
                # Save face encoding
                with open(self.face_data_file, 'wb') as f:
                    pickle.dump(face_encoding, f)
                
                self.update_status("Face registered successfully!", "#27ae60")
                messagebox.showinfo("Success", "Face registered successfully!")
            else:
                self.update_status("Registration cancelled", "#e67e22")
                
        except Exception as e:
            video_capture.release()
            cv2.destroyAllWindows()
            self.update_status("Error during registration", "#e74c3c")
            messagebox.showerror("Error", f"Registration failed: {str(e)}")
    
    def verify_face(self):
        """Verify face against registered face"""
        if not os.path.exists(self.face_data_file):
            messagebox.showerror("Error", "No face registered! Please register first.")
            return False
        
        self.update_status("Opening camera for verification...", "#3498db")
        
        try:
            # Load registered face
            with open(self.face_data_file, 'rb') as f:
                registered_encoding = pickle.load(f)
            
            # Open webcam
            video_capture = cv2.VideoCapture(0)
            
            if not video_capture.isOpened():
                raise Exception("Could not access webcam")
            
            self.update_status("Verifying face...", "#3498db")
            verified = False
            attempts = 0
            max_attempts = 100  # Try for about 3 seconds
            
            while attempts < max_attempts:
                ret, frame = video_capture.read()
                if not ret:
                    break
                
                # Display frame
                cv2.imshow('Face Verification - Please look at camera', frame)
                cv2.waitKey(1)
                
                # Find faces in frame
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                face_locations = face_recognition.face_locations(rgb_frame)
                
                if len(face_locations) > 0:
                    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)
                    
                    for face_encoding in face_encodings:
                        # Compare with registered face
                        matches = face_recognition.compare_faces([registered_encoding], face_encoding, tolerance=0.6)
                        
                        if matches[0]:
                            verified = True
                            break
                    
                    if verified:
                        break
                
                attempts += 1
            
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
            video_capture.release()
            cv2.destroyAllWindows()
            self.update_status("Verification error", "#e74c3c")
            messagebox.showerror("Error", f"Verification failed: {str(e)}")
            return False
    
    def lock_folder(self):
        """Lock selected folder with encryption"""
        # Select folder to lock
        folder_path = filedialog.askdirectory(title="Select Folder to Lock")
        
        if not folder_path:
            return
        
        try:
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
            
            # Save locked folder info
            with open("locked_folders.txt", "a") as f:
                f.write(f"{lock_path}\n")
            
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
        
        # Select .lock file
        lock_path = filedialog.askopenfilename(
            title="Select Locked File",
            filetypes=[("Lock files", "*.lock"), ("All files", "*.*")]
        )
        
        if not lock_path:
            return
        
        try:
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
