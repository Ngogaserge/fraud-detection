"""
Rule-based fraud detection checks
"""

import numpy as np
import pandas as pd


class RuleBasedDetector:
    """
    Rule-based fraud detection system
    """
    
    def __init__(self, large_amount_threshold=None):
        """
        Initialize rule-based detector
        
        Args:
            large_amount_threshold: Threshold for large amount flagging.
                                   If None, will be calculated from training data
        """
        self.large_amount_threshold = large_amount_threshold
        self.tolerance = 0.01  # Tolerance for balance error checks
    
    def fit(self, df):
        """
        Fit the detector on training data to calculate thresholds
        
        Args:
            df: Training DataFrame with 'amount' column
        """
        if self.large_amount_threshold is None:
            # Calculate 99.9th percentile
            self.large_amount_threshold = np.percentile(df['amount'], 99.9)
    
    def check_balance_errors(self, transaction):
        """
        Check for balance inconsistencies
        
        Args:
            transaction: Dictionary or Series with transaction data
            
        Returns:
            Tuple (has_error_orig, has_error_dest, error_orig, error_dest)
        """
        amount = transaction.get('amount', 0)
        oldbalanceOrg = transaction.get('oldbalanceOrg', 0)
        newbalanceOrig = transaction.get('newbalanceOrig', 0)
        oldbalanceDest = transaction.get('oldbalanceDest', 0)
        newbalanceDest = transaction.get('newbalanceDest', 0)
        
        # Calculate errors
        error_orig = newbalanceOrig + amount - oldbalanceOrg
        error_dest = oldbalanceDest + amount - newbalanceDest
        
        # Check if errors are significant
        has_error_orig = abs(error_orig) > self.tolerance
        has_error_dest = abs(error_dest) > self.tolerance
        
        return has_error_orig, has_error_dest, error_orig, error_dest
    
    def check_large_amount(self, transaction):
        """
        Check if transaction amount is unusually large
        
        Args:
            transaction: Dictionary or Series with transaction data
            
        Returns:
            Boolean indicating if transaction is flagged
        """
        if self.large_amount_threshold is None:
            return False
        
        amount = transaction.get('amount', 0)
        return amount > self.large_amount_threshold
    
    def detect(self, transaction):
        """
        Run all rule-based checks on a transaction
        
        Args:
            transaction: Dictionary or Series with transaction data
            
        Returns:
            Dictionary with detection results
        """
        # Check balance errors
        has_error_orig, has_error_dest, error_orig, error_dest = self.check_balance_errors(transaction)
        balance_error = has_error_orig or has_error_dest
        
        # Check large amount
        large_amount = self.check_large_amount(transaction)
        
        # Determine if flagged
        rule_flag = 1 if (balance_error or large_amount) else 0
        
        # Build reason
        reasons = []
        if balance_error:
            reasons.append(f"Balance error detected (errorBalanceOrig: {error_orig:.2f}, errorBalanceDest: {error_dest:.2f})")
        if large_amount:
            reasons.append(f"Large amount detected ({transaction.get('amount', 0):.2f} > {self.large_amount_threshold:.2f})")
        
        reason = "; ".join(reasons) if reasons else "No rule-based flags"
        
        return {
            'rule_flag': rule_flag,
            'balance_error': balance_error,
            'large_amount': large_amount,
            'errorBalanceOrig': error_orig,
            'errorBalanceDest': error_dest,
            'reason': reason
        }

