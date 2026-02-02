"""
Flask REST API for Fraud Detection System
"""

from flask import Flask, request, jsonify
from fraud_detection.pipeline import FraudDetectionPipeline
import traceback

app = Flask(__name__)

# Initialize pipeline
print("Initializing fraud detection pipeline...")
try:
    pipeline = FraudDetectionPipeline()
    print("Pipeline initialized successfully!")
except Exception as e:
    print(f"Warning: Could not initialize pipeline: {e}")
    pipeline = None


@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint
    """
    if pipeline is None or not pipeline.is_trained:
        return jsonify({
            'status': 'error',
            'message': 'Pipeline not ready. Please train the model first.'
        }), 503
    
    return jsonify({
        'status': 'healthy',
        'message': 'Fraud detection system is ready'
    }), 200


@app.route('/detect', methods=['POST'])
def detect_fraud():
    """
    Detect fraud in a single transaction
    
    Request body (JSON):
    {
        "step": int,
        "type": str,
        "amount": float,
        "oldbalanceOrg": float,
        "newbalanceOrig": float,
        "oldbalanceDest": float,
        "newbalanceDest": float
    }
    
    Returns:
    {
        "fraud_score": float,
        "rule_flag": int,
        "final_decision": str,
        "reason": str,
        "errorBalanceOrig": float,
        "errorBalanceDest": float
    }
    """
    if pipeline is None or not pipeline.is_trained:
        return jsonify({
            'error': 'Pipeline not ready',
            'message': 'Please train the model first by running train_model.py'
        }), 503
    
    try:
        # Get transaction data
        data = request.get_json()
        
        # Validate required fields
        required_fields = [
            'step', 'type', 'amount', 'oldbalanceOrg',
            'newbalanceOrig', 'oldbalanceDest', 'newbalanceDest'
        ]
        
        missing_fields = [field for field in required_fields if field not in data]
        if missing_fields:
            return jsonify({
                'error': 'Missing required fields',
                'missing_fields': missing_fields
            }), 400
        
        # Process transaction
        result = pipeline.process_transaction(data)
        
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({
            'error': 'Processing failed',
            'message': str(e),
            'traceback': traceback.format_exc()
        }), 500


@app.route('/detect/batch', methods=['POST'])
def detect_fraud_batch():
    """
    Detect fraud in multiple transactions
    
    Request body (JSON):
    {
        "transactions": [
            {
                "step": int,
                "type": str,
                "amount": float,
                "oldbalanceOrg": float,
                "newbalanceOrig": float,
                "oldbalanceDest": float,
                "newbalanceDest": float
            },
            ...
        ]
    }
    
    Returns:
    {
        "results": [
            {
                "fraud_score": float,
                "rule_flag": int,
                "final_decision": str,
                "reason": str,
                ...
            },
            ...
        ],
        "summary": {
            "total": int,
            "safe": int,
            "suspicious": int
        }
    }
    """
    if pipeline is None or not pipeline.is_trained:
        return jsonify({
            'error': 'Pipeline not ready',
            'message': 'Please train the model first by running train_model.py'
        }), 503
    
    try:
        # Get transactions
        data = request.get_json()
        
        if 'transactions' not in data:
            return jsonify({
                'error': 'Missing required field',
                'message': 'Request body must contain "transactions" array'
            }), 400
        
        transactions = data['transactions']
        
        if not isinstance(transactions, list):
            return jsonify({
                'error': 'Invalid format',
                'message': '"transactions" must be an array'
            }), 400
        
        # Process transactions
        results = pipeline.process_batch(transactions)
        
        # Calculate summary
        safe_count = sum(1 for r in results if r['final_decision'] == 'SAFE')
        suspicious_count = sum(1 for r in results if r['final_decision'] == 'SUSPICIOUS')
        
        return jsonify({
            'results': results,
            'summary': {
                'total': len(results),
                'safe': safe_count,
                'suspicious': suspicious_count
            }
        }), 200
    
    except Exception as e:
        return jsonify({
            'error': 'Processing failed',
            'message': str(e),
            'traceback': traceback.format_exc()
        }), 500


@app.route('/', methods=['GET'])
def index():
    """
    API documentation endpoint
    """
    return jsonify({
        'name': 'Fraud Detection System API',
        'version': '1.0.0',
        'endpoints': {
            'GET /health': 'Health check',
            'POST /detect': 'Detect fraud in a single transaction',
            'POST /detect/batch': 'Detect fraud in multiple transactions'
        },
        'example_request': {
            'step': 1,
            'type': 'TRANSFER',
            'amount': 1000000,
            'oldbalanceOrg': 5000000,
            'newbalanceOrig': 4000000,
            'oldbalanceDest': 1000000,
            'newbalanceDest': 2000000
        }
    }), 200


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("Fraud Detection System API")
    print("=" * 60)
    print("\nStarting Flask server...")
    print("API will be available at: http://localhost:5000")
    print("\nEndpoints:")
    print("  GET  /health          - Health check")
    print("  POST /detect          - Single transaction detection")
    print("  POST /detect/batch    - Batch transaction detection")
    print("\n" + "=" * 60 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)

