from flask import Blueprint, request, jsonify
from models.predictor import AlzheimerPredictor, DiabetesPredictor
from database import Database

predict_bp = Blueprint('predict', __name__)
db = Database()

# Initialize predictors (load models once at startup)
alzheimer_predictor = AlzheimerPredictor()
diabetes_predictor = DiabetesPredictor()

@predict_bp.route('/alzheimer', methods=['POST'])
def predict_alzheimer():
    """Predict Alzheimer's disease risk"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'No data provided'}), 400

        # Get prediction
        result = alzheimer_predictor.predict(data)

        # Save to database (use demo user for now)
        user_id = data.get('user_id', 1)  # Default to demo user
        db.save_test_result(
            user_id=user_id,
            test_type='alzheimer',
            score=result['score'],
            risk_level=result['risk_level'],
            input_data=data
        )

        return jsonify({
            'success': True,
            'result': result
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@predict_bp.route('/diabetes', methods=['POST'])
def predict_diabetes():
    """Predict diabetes risk"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'No data provided'}), 400

        # Validate required fields
        required_fields = ['age', 'bmi', 'glucose', 'blood_pressure']
        missing_fields = [field for field in required_fields if field not in data]

        if missing_fields:
            return jsonify({
                'error': f'Missing required fields: {", ".join(missing_fields)}'
            }), 400

        # Get prediction
        result = diabetes_predictor.predict(data)

        # Save to database
        user_id = data.get('user_id', 1)
        db.save_test_result(
            user_id=user_id,
            test_type='diabetes',
            score=result['score'],
            risk_level=result['risk_level'],
            input_data=data
        )

        return jsonify({
            'success': True,
            'result': result
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
