"""
Demo script showing fraud detection on sample transactions
"""

from fraud_detection.pipeline import FraudDetectionPipeline
import json


def print_result(transaction, result):
    """
    Pretty print transaction and result
    """
    print("=" * 80)
    print("TRANSACTION:")
    print(f"  Type: {transaction['type']}")
    print(f"  Amount: {transaction['amount']:,.2f}")
    print(f"  Origin Balance: {transaction['oldbalanceOrg']:,.2f} -> {transaction['newbalanceOrig']:,.2f}")
    print(f"  Destination Balance: {transaction['oldbalanceDest']:,.2f} -> {transaction['newbalanceDest']:,.2f}")
    print()
    print("DETECTION RESULT:")
    print(f"  Fraud Score: {result['fraud_score']:.4f}")
    print(f"  Rule Flag: {result['rule_flag']}")
    print(f"  Final Decision: {result['final_decision']}")
    print(f"  Reason: {result['reason']}")
    print("=" * 80)
    print()


def main():
    """
    Run demo with sample transactions
    """
    print("\n" + "=" * 80)
    print("FRAUD DETECTION SYSTEM - DEMO")
    print("=" * 80)
    print()
    
    # Initialize pipeline
    print("Initializing fraud detection pipeline...")
    try:
        pipeline = FraudDetectionPipeline()
        print("Pipeline initialized successfully!\n")
    except Exception as e:
        print(f"Error initializing pipeline: {e}")
        print("Please run 'python train_model.py' first to train the model.")
        return
    
    # Sample transactions
    sample_transactions = [
        {
            "name": "Normal Payment",
            "step": 1,
            "type": "PAYMENT",
            "amount": 50000,
            "oldbalanceOrg": 1000000,
            "newbalanceOrig": 950000,
            "oldbalanceDest": 500000,
            "newbalanceDest": 550000
        },
        {
            "name": "Suspicious Transfer with Balance Error",
            "step": 1,
            "type": "TRANSFER",
            "amount": 2000000,
            "oldbalanceOrg": 1000000,
            "newbalanceOrig": 500000,  # Error: should be -1000000
            "oldbalanceDest": 500000,
            "newbalanceDest": 3000000  # Error: should be 2500000
        },
        {
            "name": "Large Amount Transaction",
            "step": 1,
            "type": "CASH_OUT",
            "amount": 50000000,  # Very large amount
            "oldbalanceOrg": 60000000,
            "newbalanceOrig": 10000000,
            "oldbalanceDest": 0,
            "newbalanceDest": 0
        },
        {
            "name": "Normal Cash Out",
            "step": 1,
            "type": "CASH_OUT",
            "amount": 100000,
            "oldbalanceOrg": 500000,
            "newbalanceOrig": 400000,
            "oldbalanceDest": 0,
            "newbalanceDest": 0
        },
        {
            "name": "Suspicious Transfer - High Amount",
            "step": 1,
            "type": "TRANSFER",
            "amount": 10000000,
            "oldbalanceOrg": 15000000,
            "newbalanceOrig": 5000000,
            "oldbalanceDest": 2000000,
            "newbalanceDest": 12000000
        }
    ]
    
    # Process each transaction
    print("Processing sample transactions...\n")
    
    safe_count = 0
    suspicious_count = 0
    
    for txn in sample_transactions:
        name = txn.pop('name')
        print(f"\n[{name}]")
        result = pipeline.process_transaction(txn)
        print_result(txn, result)
        
        if result['final_decision'] == 'SAFE':
            safe_count += 1
        else:
            suspicious_count += 1
    
    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Total transactions processed: {len(sample_transactions)}")
    print(f"  Safe: {safe_count}")
    print(f"  Suspicious: {suspicious_count}")
    print("=" * 80)
    print()
    
    # Show JSON format example
    print("\nExample API Response Format:")
    print("-" * 80)
    example_result = pipeline.process_transaction(sample_transactions[1])
    print(json.dumps(example_result, indent=2))
    print()


if __name__ == '__main__':
    main()

