# Model Loader

import pickle
import os

class ModelLoader:
    """Load and manage AI models"""
    
    @staticmethod
    def load_pickle_model(model_path):
        """Load model from pickle file"""
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found: {model_path}")
        
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
        
        return model
    
    @staticmethod
    def save_pickle_model(model, save_path):
        """Save model to pickle file"""
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        with open(save_path, 'wb') as f:
            pickle.dump(model, f)
    
    @staticmethod
    def load_llama_model(model_path):
        """Load fine-tuned LLaMA model"""
        # Implementation for loading LLaMA model
        pass
    
    @staticmethod
    def get_model_info(model_path):
        """Get information about a model"""
        if not os.path.exists(model_path):
            return None
        
        return {
            'path': model_path,
            'size': os.path.getsize(model_path),
            'created': os.path.getctime(model_path)
        }
