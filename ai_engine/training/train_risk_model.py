# Train Risk Prediction Model

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score
import pickle

class RiskModelTrainer:
    """Train risk prediction model"""
    
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
    
    def train(self, X_train, y_train):
        """Train the risk model"""
        print("Training risk prediction model...")
        self.model.fit(X_train, y_train)
        print("Training complete")
    
    def evaluate(self, X_test, y_test):
        """Evaluate model on test data"""
        y_pred = self.model.predict(X_test)
        
        return {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, average='weighted'),
            'recall': recall_score(y_test, y_pred, average='weighted')
        }
    
    def save_model(self, save_path):
        """Save trained model"""
        with open(save_path, 'wb') as f:
            pickle.dump(self.model, f)
        print(f"Model saved to {save_path}")
    
    def get_feature_importance(self):
        """Get feature importance"""
        return self.model.feature_importances_

if __name__ == "__main__":
    trainer = RiskModelTrainer()
    print("Risk model trainer initialized")
