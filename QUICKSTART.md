# Quick Start Guide

## Installation

1. **Install Python 3.8+** (if not already installed)

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## Quick Start (3 Steps)

### Step 1: Train the Model

The system will automatically create synthetic data if you don't have a dataset:

```bash
python train_model.py
```

Or place your dataset at `data/transactions.csv` (from Kaggle: "Synthetic Financial Datasets for Fraud Detection")

### Step 2: Run the Demo

See the system in action with sample transactions:

```bash
python demo.py
```

### Step 3: Use the System

**Option A: Python API**
```python
from fraud_detection.pipeline import FraudDetectionPipeline

pipeline = FraudDetectionPipeline()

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

**Option B: REST API**
```bash
# Start the API server
python api.py

# In another terminal, test it:
curl -X POST http://localhost:5000/detect \
  -H "Content-Type: application/json" \
  -d '{
    "step": 1,
    "type": "TRANSFER",
    "amount": 1000000,
    "oldbalanceOrg": 5000000,
    "newbalanceOrig": 4000000,
    "oldbalanceDest": 1000000,
    "newbalanceDest": 2000000
  }'
```

**Option C: Web Dashboard**
```bash
streamlit run app.py
```
Then open http://localhost:8501 in your browser

## Expected Output

```json
{
  "fraud_score": 0.75,
  "rule_flag": 1,
  "final_decision": "SUSPICIOUS",
  "reason": "Rule-based check: Balance error detected (errorBalanceOrig: 0.0, errorBalanceDest: 0.0). ML model flagged with high fraud score (0.75 > 0.6).",
  "errorBalanceOrig": 0.0,
  "errorBalanceDest": 0.0
}
```

## Troubleshooting

### Model Not Found
- Run `python train_model.py` first
- The system will create synthetic data automatically

### Import Errors
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

### API Not Starting
- Check if port 5000 is available
- Try a different port: `app.run(port=5001)`

## Next Steps

1. Read the [README.md](README.md) for detailed documentation
2. Check [ARCHITECTURE.md](ARCHITECTURE.md) for system design
3. Review [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for project overview
4. Customize thresholds in `fraud_detection/ml_model.py` and `fraud_detection/rule_based.py`









