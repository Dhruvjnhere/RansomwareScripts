import os
import tkinter as tk
from tkinter import filedialog
from cryptography.fernet import Fernet

def decrypt_file(file_path, key):
    """Reads the encrypted file, decrypts it, and overwrites it with the original data."""
    fernet = Fernet(key)
    try:
        # Read the encrypted data
        with open(file_path, "rb") as file:
            encrypted_data = file.read()
        
        # Decrypt the data
        decrypted_data = fernet.decrypt(encrypted_data)
        
        # Overwrite the file with the plaintext data
        with open(file_path, "wb") as file:
            file.write(decrypted_data)
            
        print(f"[SUCCESS] Decrypted: {os.path.basename(file_path)}")
        
    except Exception as e:
        # This catches errors if a file wasn't encrypted by this script or the key is wrong
        print(f"[SKIP] Could not decrypt {os.path.basename(file_path)} (May already be decrypted)")

def recovery_process():
    root = tk.Tk()
    root.withdraw() # Hide the main tkinter window

    # 1. Prompt the user to select the corrupted directory FIRST
    print("Waiting for folder selection...")
    target_directory = filedialog.askdirectory(title="1. Select Corrupted Directory")

    if not target_directory:
        print("No directory selected. Exiting.")
        return
    
    print(f"Target directory selected: {target_directory}")

    # 2. Prompt the user to locate the encryption_key.txt file
    print("Waiting for key file selection...")
    key_file_path = filedialog.askopenfilename(
        title="2. Select Encryption Key File",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )

    if not key_file_path:
        print("No key file selected. Exiting.")
        return

    # Read the key from the selected file
    try:
        with open(key_file_path, "rb") as key_file:
            key = key_file.read()
    except Exception as e:
        print(f"Error reading the key file: {e}")
        return

    print("\nStarting decryption process...")
    
    # 3. Iterate through the selected folder and decrypt the files
    for filename in os.listdir(target_directory):
        file_path = os.path.join(target_directory, filename)
        
        # Ensure we are only trying to decrypt files, not sub-directories
        if os.path.isfile(file_path):
            decrypt_file(file_path, key)

    print("\nDecryption process complete. Please check your folder.")

if __name__ == "__main__":
    recovery_process()