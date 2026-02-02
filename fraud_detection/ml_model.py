"""
Machine learning model for fraud detection
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
import joblib
import os


class FraudMLModel:
    """
    Machine learning model for fraud detection
    """
    
    def __init__(self, model_type='random_forest', threshold=0.6):
        """
        Initialize ML model
        
        Args:
            model_type: 'random_forest' or 'logistic_regression'
            threshold: Fraud probability threshold (0-1)
        """
        self.model_type = model_type
        self.threshold = threshold
        self.model = None
        self.feature_columns = None
        
        if model_type == 'random_forest':
            self.model = RandomForestClassifier(
                n_estimators=100,
                max_depth=10,
                random_state=42,
                class_weight='balanced'
            )
        elif model_type == 'logistic_regression':
            self.model = LogisticRegression(
                random_state=42,
                class_weight='balanced',
                max_iter=1000
            )
        else:
            raise ValueError(f"Unknown model type: {model_type}")
    
    def prepare_features(self, df):
        """
        Prepare features for model training/prediction
        
        Args:
            df: DataFrame with transaction data
            
        Returns:
            DataFrame with feature columns
        """
        from .data_loader import preprocess_data
        
        df_processed = preprocess_data(df)
        feature_cols = [
            'step',
            'type_encoded',
            'amount',
            'balanceOrigRatio',
            'balanceDestRatio',
            'errorBalanceOrig',
            'errorBalanceDest'
        ]
        
        self.feature_columns = feature_cols
        return df_processed[feature_cols]
    
    def train(self, df, target_col='isFraud', test_size=0.2):
        """
        Train the model on transaction data
        
        Args:
            df: Training DataFrame
            target_col: Name of the target column
            test_size: Proportion of data to use for testing
            
        Returns:
            Dictionary with training metrics
        """
        # Prepare features
        X = self.prepare_features(df)
        y = df[target_col]
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42, stratify=y
        )
        
        # Train model
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        y_pred_proba = self.model.predict_proba(X_test)[:, 1]
        
        metrics = {
            'classification_report': classification_report(y_test, y_pred),
            'confusion_matrix': confusion_matrix(y_test, y_pred).tolist(),
            'roc_auc': roc_auc_score(y_test, y_pred_proba)
        }
        
        return metrics
    
    def predict_proba(self, transaction):
        """
        Predict fraud probability for a single transaction
        
        Args:
            transaction: Dictionary or Series with transaction data
            
        Returns:
            Fraud probability (0-1)
        """
        if self.model is None:
            raise ValueError("Model not trained. Call train() first.")
        
        # Convert transaction to DataFrame
        if isinstance(transaction, dict):
            df = pd.DataFrame([transaction])
        else:
            df = pd.DataFrame([transaction])
        
        # Prepare features
        from .data_loader import preprocess_data
        df_processed = preprocess_data(df)
        
        # Extract features
        features = df_processed[self.feature_columns].values
        
        # Predict
        proba = self.model.predict_proba(features)[0, 1]
        return proba
    
    def predict(self, transaction):
        """
        Predict fraud label for a transaction
        
        Args:
            transaction: Dictionary or Series with transaction data
            
        Returns:
            1 if fraud, 0 otherwise
        """
        proba = self.predict_proba(transaction)
        return 1 if proba > self.threshold else 0
    
    def save(self, filepath='models/fraud_model.joblib'):
        """
        Save the trained model
        
        Args:
            filepath: Path to save the model
        """
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        joblib.dump({
            'model': self.model,
            'feature_columns': self.feature_columns,
            'threshold': self.threshold,
            'model_type': self.model_type
        }, filepath)
    
    def load(self, filepath='models/fraud_model.joblib'):
        """
        Load a trained model
        
        Args:
            filepath: Path to the saved model
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Model file not found: {filepath}")
        
        data = joblib.load(filepath)
        self.model = data['model']
        self.feature_columns = data['feature_columns']
        self.threshold = data.get('threshold', 0.6)
        self.model_type = data.get('model_type', 'random_forest')

