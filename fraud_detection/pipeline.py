"""
Main fraud detection pipeline combining rule-based and ML approaches
"""

import os
from .rule_based import RuleBasedDetector
from .ml_model import FraudMLModel
from .data_loader import load_data, create_synthetic_data


class FraudDetectionPipeline:
    """
    Main fraud detection pipeline
    """
    
    def __init__(self, model_path='models/fraud_model.joblib', use_synthetic_if_missing=True):
        """
        Initialize the fraud detection pipeline
        
        Args:
            model_path: Path to saved model file
            use_synthetic_if_missing: If True, create synthetic data if dataset not found
        """
        self.rule_detector = RuleBasedDetector()
        self.ml_model = FraudMLModel()
        self.is_trained = False
        
        # Try to load existing model
        if os.path.exists(model_path):
            try:
                self.ml_model.load(model_path)
                self.is_trained = True
            except Exception as e:
                print(f"Warning: Could not load model from {model_path}: {e}")
                print("Model will need to be trained.")
        
        # If model not loaded, try to train it
        if not self.is_trained:
            try:
                self._train_model(use_synthetic_if_missing)
            except Exception as e:
                print(f"Warning: Could not train model: {e}")
                print("Pipeline initialized but model not ready. Please train the model first.")
    
    def _train_model(self, use_synthetic_if_missing=True):
        """
        Train the model (internal method)
        
        Args:
            use_synthetic_if_missing: If True, create synthetic data if dataset not found
        """
        # Try to load data
        try:
            df = load_data('data/transactions.csv')
        except FileNotFoundError:
            if use_synthetic_if_missing:
                print("Dataset not found. Creating synthetic data for training...")
                df = create_synthetic_data(n_samples=10000, fraud_ratio=0.001)
                os.makedirs('data', exist_ok=True)
                df.to_csv('data/transactions.csv', index=False)
            else:
                raise
        
        # Fit rule detector
        self.rule_detector.fit(df)
        
        # Train ML model
        print("Training ML model...")
        metrics = self.ml_model.train(df)
        print(f"Model trained. ROC-AUC: {metrics['roc_auc']:.4f}")
        
        # Save model
        os.makedirs('models', exist_ok=True)
        self.ml_model.save('models/fraud_model.joblib')
        
        self.is_trained = True
    
    def process_transaction(self, transaction):
        """
        Process a single transaction through the fraud detection pipeline
        
        Args:
            transaction: Dictionary with transaction data. Required fields:
                - step: int
                - type: str (PAYMENT, TRANSFER, CASH_OUT, etc.)
                - amount: float
                - oldbalanceOrg: float
                - newbalanceOrig: float
                - oldbalanceDest: float
                - newbalanceDest: float
        
        Returns:
            Dictionary with detection results:
                - fraud_score: float (0-1)
                - rule_flag: int (0 or 1)
                - final_decision: str ("SAFE" or "SUSPICIOUS")
                - reason: str (explanation)
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Please train the model first or load a saved model.")
        
        # Rule-based detection
        rule_result = self.rule_detector.detect(transaction)
        rule_flag = rule_result['rule_flag']
        
        # ML-based detection
        try:
            fraud_score = self.ml_model.predict_proba(transaction)
        except Exception as e:
            print(f"Warning: ML prediction failed: {e}")
            fraud_score = 0.0
        
        # Decision logic
        if fraud_score > self.ml_model.threshold or rule_flag == 1:
            final_decision = "SUSPICIOUS"
        else:
            final_decision = "SAFE"
        
        # Build comprehensive reason
        reasons = []
        if rule_flag == 1:
            reasons.append(f"Rule-based check: {rule_result['reason']}")
        if fraud_score > self.ml_model.threshold:
            reasons.append(f"ML model flagged with high fraud score ({fraud_score:.3f} > {self.ml_model.threshold})")
        if not reasons:
            reasons.append("Transaction passed all checks")
        
        reason = ". ".join(reasons) + "."
        
        return {
            'fraud_score': float(fraud_score),
            'rule_flag': int(rule_flag),
            'final_decision': final_decision,
            'reason': reason,
            'errorBalanceOrig': float(rule_result.get('errorBalanceOrig', 0)),
            'errorBalanceDest': float(rule_result.get('errorBalanceDest', 0))
        }
    
    def process_batch(self, transactions):
        """
        Process multiple transactions
        
        Args:
            transactions: List of transaction dictionaries
        
        Returns:
            List of detection results
        """
        return [self.process_transaction(txn) for txn in transactions]

