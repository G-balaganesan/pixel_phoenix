# Prepare Dataset for Training

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

class DatasetPreparation:
    """Prepare dataset for model training"""
    
    @staticmethod
    def load_data(data_path):
        """Load dataset from file"""
        if data_path.endswith('.csv'):
            return pd.read_csv(data_path)
        elif data_path.endswith('.json'):
            return pd.read_json(data_path)
        else:
            raise ValueError("Unsupported file format")
    
    @staticmethod
    def clean_data(df):
        """Clean and preprocess data"""
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Handle missing values
        df = df.fillna(df.mean(numeric_only=True))
        
        return df
    
    @staticmethod
    def split_data(X, y, test_size=0.2, random_state=42):
        """Split data into train and test sets"""
        return train_test_split(X, y, test_size=test_size, random_state=random_state)
    
    @staticmethod
    def normalize_features(X):
        """Normalize feature matrix"""
        mean = np.mean(X, axis=0)
        std = np.std(X, axis=0)
        return (X - mean) / std

if __name__ == "__main__":
    # Example usage
    print("Dataset preparation module loaded")
