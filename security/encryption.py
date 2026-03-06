# Encryption Module

from cryptography.fernet import Fernet
import os

class EncryptionService:
    """Handle encryption and decryption operations"""
    
    def __init__(self, key=None):
        if key is None:
            key = self.generate_key()
        self.cipher = Fernet(key)
    
    @staticmethod
    def generate_key():
        """Generate a new encryption key"""
        return Fernet.generate_key()
    
    def encrypt_data(self, data):
        """Encrypt data"""
        if isinstance(data, str):
            data = data.encode()
        return self.cipher.encrypt(data)
    
    def decrypt_data(self, encrypted_data):
        """Decrypt data"""
        decrypted = self.cipher.decrypt(encrypted_data)
        return decrypted.decode()
    
    def encrypt_file(self, file_path, output_path):
        """Encrypt a file"""
        with open(file_path, 'rb') as f:
            data = f.read()
        
        encrypted = self.encrypt_data(data)
        
        with open(output_path, 'wb') as f:
            f.write(encrypted)
    
    def decrypt_file(self, file_path, output_path):
        """Decrypt a file"""
        with open(file_path, 'rb') as f:
            encrypted_data = f.read()
        
        decrypted = self.cipher.decrypt(encrypted_data)
        
        with open(output_path, 'wb') as f:
            f.write(decrypted)

if __name__ == "__main__":
    encryption = EncryptionService()
    print("Encryption service initialized")
