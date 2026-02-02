# Fraud Detection System for Mobile Money Transactions (Rwanda)

## Overview

This MVP system detects suspicious and potentially fraudulent mobile money transactions using a combination of rule-based checks and machine learning scoring. The system is designed for mobile money transactions in Rwanda and can process transactions in real-time.

## System Architecture

The fraud detection pipeline consists of three main components:

1. **Rule-Based Checks**: Detects balance inconsistencies and flags unusually large transactions
2. **Machine Learning Model**: Uses Random Forest to score transactions based on historical patterns
3. **Decision Layer**: Combines rule-based flags and ML scores to make final decisions

## Features

### Rule-Based Detection
- **Balance Error Detection**: Identifies transactions with inconsistent balance calculations
  - `errorBalanceOrig = newbalanceOrig + amount - oldbalanceOrg`
  - `errorBalanceDest = oldbalanceDest + amount - newbalanceDest`
- **Large Amount Flagging**: Marks transactions above the 99.9th percentile
- **Rapid Balance Drops**: Detects suspicious withdrawal patterns

### Machine Learning Scoring
- Trained on historical transaction data
- Features include: step, type, amount, balance ratios, and error calculations
- Outputs fraud probability score (0-1)
- Default threshold: 0.6

### Decision Logic
```
If (fraud_score > 0.6) OR (rule_flag == 1):
    decision = "SUSPICIOUS"
else:
    decision = "SAFE"
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Download the dataset:
   - Visit Kaggle: "Synthetic Financial Datasets for Fraud Detection"
   - Place the CSV file in the `data/` directory as `transactions.csv`
   - Or use the synthetic data generator included

3. Train the model:
```bash
python train_model.py
```

## Usage

### Python API

```python
from fraud_detection.pipeline import FraudDetectionPipeline

# Initialize pipeline
pipeline = FraudDetectionPipeline()

# Process a transaction
transaction = {
    "step": 1,
    "type": "TRANSFER",
    "amount": 1000000,
    "oldbalanceOrg": 5000000,
    "newbalanceOrig": 4000000,
    "oldbalanceDest": 1000000,
    "newbalanceDest": 2000000
}

result = pipeline.process_transaction(transaction)
print(result)
```

### Command Line Demo

```bash
python demo.py
```

### Web Dashboard

```bash
streamlit run app.py
```

## API Response Format

```json
{
  "fraud_score": 0.75,
  "rule_flag": 1,
  "final_decision": "SUSPICIOUS",
  "reason": "Transaction flagged by rule-based checks: Balance error detected (errorBalanceOrig: 0.0, errorBalanceDest: 0.0). Also flagged by ML model with high fraud score (0.75)."
}
```

## Project Structure

```
fraud_detection/
├── __init__.py
├── data_loader.py      # Data loading and preprocessing
├── rule_based.py       # Rule-based fraud checks
├── ml_model.py         # ML model training and prediction
├── pipeline.py         # Main fraud detection pipeline
└── api.py              # API interface

train_model.py          # Model training script
demo.py                 # Demo script with examples
app.py                  # Streamlit dashboard
requirements.txt        # Dependencies
README.md               # This file
```

## Model Performance

The model is trained on synthetic financial data and achieves:
- Accuracy: ~99%+
- Precision: High for fraud detection
- Recall: Optimized for catching fraudulent transactions

## Notes

- This is an MVP system designed for demonstration purposes
- For production use, additional features and validation would be required
- The model should be retrained periodically with new data
- Threshold tuning may be needed based on business requirements

