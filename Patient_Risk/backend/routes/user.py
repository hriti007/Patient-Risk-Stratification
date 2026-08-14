from flask import Blueprint, request, jsonify
from database import Database

user_bp = Blueprint('user', __name__)
db = Database()

@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user information"""
    try:
        user = db.get_user(user_id)

        if not user:
            return jsonify({'error': 'User not found'}), 404

        return jsonify({
            'success': True,
            'user': user
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@user_bp.route('/<int:user_id>/history', methods=['GET'])
def get_user_history(user_id):
    """Get user test history"""
    try:
        limit = request.args.get('limit', 50, type=int)
        history = db.get_user_history(user_id, limit)

        return jsonify({
            'success': True,
            'history': history
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@user_bp.route('/<int:user_id>/stats', methods=['GET'])
def get_user_stats(user_id):
    """Get user statistics"""
    try:
        history = db.get_user_history(user_id, limit=100)

        # Calculate stats
        total_tests = len(history)
        alzheimer_tests = len([h for h in history if h['test_type'] == 'alzheimer'])
        diabetes_tests = len([h for h in history if h['test_type'] == 'diabetes'])

        # Average scores
        avg_alzheimer_score = None
        avg_diabetes_score = None

        if alzheimer_tests > 0:
            alzheimer_scores = [h['score'] for h in history if h['test_type'] == 'alzheimer']
            avg_alzheimer_score = round(sum(alzheimer_scores) / len(alzheimer_scores), 1)

        if diabetes_tests > 0:
            diabetes_scores = [h['score'] for h in history if h['test_type'] == 'diabetes']
            avg_diabetes_score = round(sum(diabetes_scores) / len(diabetes_scores), 1)

        return jsonify({
            'success': True,
            'stats': {
                'total_tests': total_tests,
                'alzheimer_tests': alzheimer_tests,
                'diabetes_tests': diabetes_tests,
                'avg_alzheimer_score': avg_alzheimer_score,
                'avg_diabetes_score': avg_diabetes_score
            }
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500
