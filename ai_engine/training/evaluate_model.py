# Evaluate Trained Models

import numpy as np
from sklearn.metrics import confusion_matrix, classification_report, roc_auc_score

class ModelEvaluator:
    """Evaluate trained models"""
    
    @staticmethod
    def evaluate_classification_model(model, X_test, y_test):
        """Evaluate classification model"""
        y_pred = model.predict(X_test)
        y_proba = model.predict_proba(X_test)[:, 1]
        
        cm = confusion_matrix(y_test, y_pred)
        
        return {
            'confusion_matrix': cm.tolist(),
            'classification_report': classification_report(y_test, y_pred, output_dict=True),
            'roc_auc_score': roc_auc_score(y_test, y_proba)
        }
    
    @staticmethod
    def evaluate_regression_model(model, X_test, y_test):
        """Evaluate regression model"""
        y_pred = model.predict(X_test)
        
        mse = np.mean((y_test - y_pred) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(y_test - y_pred))
        
        return {
            'mse': float(mse),
            'rmse': float(rmse),
            'mae': float(mae)
        }
    
    @staticmethod
    def compare_models(models, X_test, y_test):
        """Compare multiple models"""
        results = {}
        for name, model in models.items():
            results[name] = ModelEvaluator.evaluate_classification_model(
                model, X_test, y_test
            )
        return results

if __name__ == "__main__":
    print("Model evaluator module loaded")
