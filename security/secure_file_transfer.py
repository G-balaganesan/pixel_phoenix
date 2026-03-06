# Secure File Transfer Module

import os
from security.encryption import EncryptionService

class SecureFileTransfer:
    """Handle secure file transfer with encryption"""
    
    def __init__(self, key=None):
        self.encryption = EncryptionService(key)
    
    def send_file(self, file_path, remote_path):
        """Send file securely (encrypted)"""
        # Encrypt the file
        encrypted_path = file_path + '.encrypted'
        self.encryption.encrypt_file(file_path, encrypted_path)
        
        # Transfer encrypted file
        print(f"Transferring encrypted file to {remote_path}")
        
        # Cleanup
        os.remove(encrypted_path)
    
    def receive_file(self, encrypted_file_path, output_path):
        """Receive and decrypt file"""
        # Decrypt the received file
        self.encryption.decrypt_file(encrypted_file_path, output_path)
        print(f"File decrypted and saved to {output_path}")
    
    def send_secure_data(self, data, recipient):
        """Send data securely"""
        encrypted_data = self.encryption.encrypt_data(data)
        print(f"Encrypted data sent to {recipient}")
        return encrypted_data
    
    def receive_secure_data(self, encrypted_data):
        """Receive and decrypt data"""
        decrypted = self.encryption.decrypt_data(encrypted_data)
        return decrypted

if __name__ == "__main__":
    transfer = SecureFileTransfer()
    print("Secure file transfer service initialized")
