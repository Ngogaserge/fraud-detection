"""
Data loading and preprocessing module
"""

import pandas as pd
import numpy as np
import os


def load_data(file_path='data/transactions.csv'):
    """
    Load transaction data from CSV file
    
    Args:
        file_path: Path to the CSV file
        
    Returns:
        DataFrame with transaction data
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Data file not found: {file_path}. Please download the dataset.")
    
    df = pd.read_csv(file_path)
    return df


def preprocess_data(df):
    """
    Preprocess transaction data for model training
    
    Args:
        df: Raw transaction DataFrame
        
    Returns:
        Preprocessed DataFrame with engineered features
    """
    df = df.copy()
    
    # Calculate balance errors
    df['errorBalanceOrig'] = df['newbalanceOrig'] + df['amount'] - df['oldbalanceOrg']
    df['errorBalanceDest'] = df['oldbalanceDest'] + df['amount'] - df['newbalanceDest']
    
    # Calculate balance ratios (avoid division by zero)
    df['balanceOrigRatio'] = np.where(
        df['oldbalanceOrg'] != 0,
        df['newbalanceOrig'] / df['oldbalanceOrg'],
        0
    )
    df['balanceDestRatio'] = np.where(
        df['oldbalanceDest'] != 0,
        df['newbalanceDest'] / df['oldbalanceDest'],
        0
    )
    
    # Encode transaction type
    type_mapping = {
        'PAYMENT': 0,
        'TRANSFER': 1,
        'CASH_OUT': 2,
        'CASH_IN': 3,
        'DEBIT': 4
    }
    df['type_encoded'] = df['type'].map(type_mapping).fillna(-1)
    
    return df


def get_feature_columns():
    """
    Get list of feature columns for model training
    
    Returns:
        List of feature column names
    """
    return [
        'step',
        'type_encoded',
        'amount',
        'balanceOrigRatio',
        'balanceDestRatio',
        'errorBalanceOrig',
        'errorBalanceDest'
    ]


def create_synthetic_data(n_samples=10000, fraud_ratio=0.001):
    """
    Create synthetic transaction data for testing if dataset is not available
    
    Args:
        n_samples: Number of samples to generate
        fraud_ratio: Ratio of fraudulent transactions
        
    Returns:
        DataFrame with synthetic transaction data
    """
    np.random.seed(42)
    
    n_fraud = int(n_samples * fraud_ratio)
    n_normal = n_samples - n_fraud
    
    # Normal transactions
    normal_data = {
        'step': np.random.randint(1, 744, n_normal),
        'type': np.random.choice(['PAYMENT', 'TRANSFER', 'CASH_OUT', 'CASH_IN', 'DEBIT'], n_normal),
        'amount': np.random.lognormal(mean=8, sigma=1.5, size=n_normal),
        'oldbalanceOrg': np.random.lognormal(mean=9, sigma=1.5, size=n_normal),
        'newbalanceOrig': np.random.lognormal(mean=9, sigma=1.5, size=n_normal),
        'oldbalanceDest': np.random.lognormal(mean=8, sigma=1.5, size=n_normal),
        'newbalanceDest': np.random.lognormal(mean=8, sigma=1.5, size=n_normal),
        'isFraud': 0
    }
    
    # Fraudulent transactions (with balance errors and large amounts)
    fraud_data = {
        'step': np.random.randint(1, 744, n_fraud),
        'type': np.random.choice(['TRANSFER', 'CASH_OUT'], n_fraud),
        'amount': np.random.lognormal(mean=12, sigma=2, size=n_fraud),  # Larger amounts
        'oldbalanceOrg': np.random.lognormal(mean=9, sigma=1.5, size=n_fraud),
        'newbalanceOrig': np.random.lognormal(mean=7, sigma=1.5, size=n_fraud),  # Inconsistent
        'oldbalanceDest': np.random.lognormal(mean=8, sigma=1.5, size=n_fraud),
        'newbalanceDest': np.random.lognormal(mean=10, sigma=1.5, size=n_fraud),  # Inconsistent
        'isFraud': 1
    }
    
    # Combine
    normal_df = pd.DataFrame(normal_data)
    fraud_df = pd.DataFrame(fraud_data)
    df = pd.concat([normal_df, fraud_df], ignore_index=True)
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # Fix balance inconsistencies for normal transactions
    normal_mask = df['isFraud'] == 0
    df.loc[normal_mask, 'newbalanceOrig'] = df.loc[normal_mask, 'oldbalanceOrg'] - df.loc[normal_mask, 'amount']
    df.loc[normal_mask, 'newbalanceDest'] = df.loc[normal_mask, 'oldbalanceDest'] + df.loc[normal_mask, 'amount']
    
    # Ensure non-negative balances
    df['oldbalanceOrg'] = df['oldbalanceOrg'].abs()
    df['newbalanceOrig'] = df['newbalanceOrig'].abs()
    df['oldbalanceDest'] = df['oldbalanceDest'].abs()
    df['newbalanceDest'] = df['newbalanceDest'].abs()
    
    return df

