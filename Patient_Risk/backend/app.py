from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from database import Database
from routes.predict import predict_bp
from routes.user import user_bp

def create_app():
    """Application factory"""
    app = Flask(__name__)
    app.config.from_object(Config)

    # Enable CORS
    CORS(app, origins=Config.CORS_ORIGINS)

    # Initialize database
    db = Database()

    # Register blueprints
    app.register_blueprint(predict_bp, url_prefix=f'{Config.API_PREFIX}/predict')
    app.register_blueprint(user_bp, url_prefix=f'{Config.API_PREFIX}/user')

    # Health check endpoint
    @app.route(f'{Config.API_PREFIX}/health')
    def health_check():
        return jsonify({
            'status': 'healthy',
            'service': 'NeuroRisk AI API',
            'version': '1.0.0'
        })

    # Root endpoint
    @app.route('/')
    def index():
        return jsonify({
            'message': 'NeuroRisk AI API',
            'endpoints': {
                'health': f'{Config.API_PREFIX}/health',
                'predict_alzheimer': f'{Config.API_PREFIX}/predict/alzheimer',
                'predict_diabetes': f'{Config.API_PREFIX}/predict/diabetes',
                'user_info': f'{Config.API_PREFIX}/user/<user_id>',
                'user_history': f'{Config.API_PREFIX}/user/<user_id>/history',
                'user_stats': f'{Config.API_PREFIX}/user/<user_id>/stats'
            }
        })

    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Endpoint not found'}), 404

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Internal server error'}), 500

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=Config.DEBUG
    )
