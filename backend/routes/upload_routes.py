from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
from pathlib import Path
import os
import uuid
from services import AnalysisService

upload_bp = Blueprint('upload', __name__)
ALLOWED_EXTENSIONS = {'.py', '.js', '.ts', '.jsx', '.tsx', '.java'}

@upload_bp.route('/upload', methods=['POST'])
def upload_files():
    """Upload files for analysis"""
    
    # Check if files are in request
    files = []
    if 'files' in request.files:
        files = request.files.getlist('files')
    elif 'files[]' in request.files:
        files = request.files.getlist('files[]')
    else:
        files = list(request.files.values())

    if not files:
        print('Upload failed: no file parts found', request.content_type, request.files.keys())
        return jsonify({'error': 'No files provided'}), 400
    
    # Create upload directory
    upload_dir = Path('uploads') / str(uuid.uuid4())
    upload_dir.mkdir(parents=True, exist_ok=True)
    
    uploaded_paths = []
    
    for file in files:
        filename = secure_filename(file.filename)
        
        # Check file extension
        if not any(filename.endswith(ext) for ext in ALLOWED_EXTENSIONS):
            continue
        
        file_path = upload_dir / filename
        file.save(str(file_path))
        uploaded_paths.append(str(file_path))
    
    if not uploaded_paths:
        return jsonify({'error': 'No valid files to process'}), 400
    
    # Start analysis
    try:
        analysis_service = AnalysisService()
        analysis = analysis_service.analyze_files(uploaded_paths)
        
        # Cache results
        analysis_service.cache_analysis(analysis)
        
        return jsonify({
            'analysis_id': analysis.id,
            'status': 'completed',
            'modules_analyzed': len(analysis.modules),
            'uploaded_files': len(uploaded_paths)
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@upload_bp.route('/upload-directory', methods=['POST'])
def upload_directory():
    """Upload a directory for analysis"""
    
    data = request.get_json()
    
    if not data or 'directory_path' not in data:
        return jsonify({'error': 'No directory path provided'}), 400
    
    directory_path = data['directory_path']
    
    # Validate directory exists
    if not os.path.isdir(directory_path):
        return jsonify({'error': 'Directory not found'}), 404
    
    # Find all supported files
    file_paths = []
    for root, dirs, files in os.walk(directory_path):
        for file in files:
            if any(file.endswith(ext) for ext in ALLOWED_EXTENSIONS):
                file_paths.append(os.path.join(root, file))
    
    if not file_paths:
        return jsonify({'error': 'No supported files found in directory'}), 400
    
    # Analyze files
    try:
        analysis_service = AnalysisService()
        analysis = analysis_service.analyze_files(file_paths)
        
        # Cache results
        analysis_service.cache_analysis(analysis)
        
        return jsonify({
            'analysis_id': analysis.id,
            'status': 'completed',
            'modules_analyzed': len(analysis.modules),
            'files_processed': len(file_paths)
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
