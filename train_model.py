"""
Script to train the fraud detection model
"""

import os
from fraud_detection.data_loader import load_data, create_synthetic_data
from fraud_detection.rule_based import RuleBasedDetector
from fraud_detection.ml_model import FraudMLModel


def main():
    """
    Train the fraud detection model
    """
    print("=" * 60)
    print("Fraud Detection Model Training")
    print("=" * 60)
    
    # Load or create data
    data_path = 'data/transactions.csv'
    if os.path.exists(data_path):
        print(f"Loading data from {data_path}...")
        df = load_data(data_path)
    else:
        print("Dataset not found. Creating synthetic data...")
        os.makedirs('data', exist_ok=True)
        df = create_synthetic_data(n_samples=10000, fraud_ratio=0.001)
        df.to_csv(data_path, index=False)
        print(f"Synthetic data created and saved to {data_path}")
    
    print(f"Dataset shape: {df.shape}")
    print(f"Fraud cases: {df['isFraud'].sum()} ({df['isFraud'].mean()*100:.2f}%)")
    print()
    
    # Initialize and fit rule detector
    print("Fitting rule-based detector...")
    rule_detector = RuleBasedDetector()
    rule_detector.fit(df)
    print(f"Large amount threshold (99.9th percentile): {rule_detector.large_amount_threshold:,.2f}")
    print()
    
    # Train ML model
    print("Training ML model (Random Forest)...")
    ml_model = FraudMLModel(model_type='random_forest', threshold=0.6)
    metrics = ml_model.train(df)
    
    print("\nModel Performance:")
    print("-" * 60)
    print(metrics['classification_report'])
    print(f"\nROC-AUC Score: {metrics['roc_auc']:.4f}")
    print(f"Confusion Matrix:")
    print(metrics['confusion_matrix'])
    print()
    
    # Save model
    os.makedirs('models', exist_ok=True)
    model_path = 'models/fraud_model.joblib'
    ml_model.save(model_path)
    print(f"Model saved to {model_path}")
    print()
    
    print("=" * 60)
    print("Training completed successfully!")
    print("=" * 60)


if __name__ == '__main__':
    main()

