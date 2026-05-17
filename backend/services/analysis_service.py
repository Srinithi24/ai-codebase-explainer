import os
import json
from typing import List, Dict, Any, Optional
from pathlib import Path
from parsers import get_parser
from models import CodeModule, CodeAnalysis, CodeFunction, CodeClass

class AnalysisService:
    """Service for analyzing codebases"""
    
    def __init__(self):
        try:
            from services.openai_service import OpenAIService
            self.openai_service = OpenAIService()
        except:
            self.openai_service = None
        
        self.cache_dir = Path(os.getenv('CACHE_DIR', './cache'))
        self.cache_dir.mkdir(exist_ok=True)
    
    def analyze_files(self, file_paths: List[str]) -> CodeAnalysis:
        """Analyze a list of files"""
        
        modules = []
        
        for file_path in file_paths:
            module = self._parse_file(file_path)
            if module:
                modules.append(module)
        
        # Create analysis object
        analysis = CodeAnalysis(id='', modules=modules)
        
        # Generate AI explanations if we have modules and OpenAI is available
        if modules and self.openai_service:
            try:
                analysis.architecture = self.openai_service.explain_architecture(
                    self._modules_to_dict(modules)
                )
                analysis.dependencies = self.openai_service.explain_dependencies(
                    self._modules_to_dict(modules)
                )
            except Exception as e:
                print(f"Warning: Could not generate AI explanations: {str(e)}")
        
        return analysis
    
    def _parse_file(self, file_path: str) -> Optional[CodeModule]:
        """Parse a single file"""
        
        # Determine language from extension
        for lang in ['python', 'javascript', 'java']:
            try:
                parser = get_parser(lang)
                if parser.is_supported(file_path):
                    parsed = parser.parse_file(file_path)
                    
                    # Convert to CodeModule
                    return CodeModule(
                        name=parsed.name,
                        path=file_path,
                        language=parsed.language,
                        functions=parsed.functions,
                        classes=parsed.classes,
                        imports=parsed.imports,
                        exports=parsed.exports
                    )
            except Exception as e:
                print(f"Error parsing {file_path}: {str(e)}")
                continue
        
        return None
    
    def _modules_to_dict(self, modules: List[CodeModule]) -> Dict[str, Any]:
        """Convert modules to dictionary for API"""
        return {
            'modules': [m.to_dict() for m in modules],
            'module_count': len(modules),
            'languages': list(set(m.language for m in modules))
        }
    
    def cache_analysis(self, analysis: CodeAnalysis) -> str:
        """Cache analysis results"""
        
        cache_file = self.cache_dir / f"{analysis.id}.json"
        with open(cache_file, 'w') as f:
            f.write(analysis.to_json())
        
        return str(cache_file)
    
    def get_cached_analysis(self, analysis_id: str) -> Optional[CodeAnalysis]:
        """Retrieve cached analysis"""
        
        cache_file = self.cache_dir / f"{analysis_id}.json"
        if cache_file.exists():
            with open(cache_file, 'r') as f:
                data = json.load(f)
            
            # Reconstruct modules with proper nested objects
            modules = []
            for m in data.get('modules', []):
                functions = [CodeFunction(**f) for f in m.get('functions', [])]
                classes = [CodeClass(**c) for c in m.get('classes', [])]
                modules.append(CodeModule(
                    name=m['name'],
                    path=m['path'],
                    language=m['language'],
                    functions=functions,
                    classes=classes,
                    imports=m.get('imports', []),
                    exports=m.get('exports', [])
                ))
            
            # Reconstruct CodeAnalysis from dict
            return CodeAnalysis(
                id=data['id'],
                modules=modules,
                architecture=data.get('architecture'),
                dependencies=data.get('dependencies'),
                function_explanations=data.get('function_explanations'),
                created_at=data.get('created_at')
            )
        
        return None
