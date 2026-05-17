from flask import Blueprint, jsonify
from services import AnalysisService

analysis_bp = Blueprint('analysis', __name__)

@analysis_bp.route('/analyze/<analysis_id>', methods=['GET'])
def get_analysis(analysis_id):
    """Get analysis results"""
    
    try:
        service = AnalysisService()
        analysis = service.get_cached_analysis(analysis_id)
        
        if not analysis:
            return jsonify({'error': 'Analysis not found'}), 404
        
        return jsonify(analysis.to_dict()), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/results/<analysis_id>', methods=['GET'])
def get_results(analysis_id):
    """Get formatted analysis results"""
    
    try:
        service = AnalysisService()
        analysis = service.get_cached_analysis(analysis_id)
        
        if not analysis:
            return jsonify({'error': 'Analysis not found'}), 404
        
        return jsonify({
            'id': analysis.id,
            'architecture': analysis.architecture,
            'dependencies': analysis.dependencies,
            'modules_count': len(analysis.modules),
            'languages': list(set(m.language for m in analysis.modules)),
            'created_at': analysis.created_at
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
