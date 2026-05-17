import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Enable CORS for all routes
CORS(app)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = int(os.getenv('MAX_UPLOAD_SIZE_MB', 50)) * 1024 * 1024
app.config['OPENAI_API_KEY'] = os.getenv('OPENAI_API_KEY')

# Create necessary directories
os.makedirs('cache', exist_ok=True)
os.makedirs('uploads', exist_ok=True)
os.makedirs('results', exist_ok=True)

# Import routes
from routes.upload_routes import upload_bp
from routes.analysis_routes import analysis_bp

# Register blueprints
app.register_blueprint(upload_bp, url_prefix='/api')
app.register_blueprint(analysis_bp, url_prefix='/api')

@app.route('/health', methods=['GET'])
def health_check():
    return {'status': 'ok'}, 200

@app.route('/', methods=['GET'])
def index():
    return {
        'name': 'AI Codebase Explainer API',
        'version': '0.1.0',
        'endpoints': {
            'health': '/health',
            'upload': 'POST /api/upload',
            'analyze': 'GET /api/analyze/<analysis_id>',
            'results': 'GET /api/results/<analysis_id>'
        }
    }, 200

if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 5000))
    app.run(debug=os.getenv('FLASK_DEBUG', True), port=port)
