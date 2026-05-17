from dataclasses import dataclass, asdict
from typing import List, Dict, Any, Optional
from datetime import datetime
import uuid
import json

@dataclass
class CodeFunction:
    """Represents a function/method in code"""
    name: str
    language: str
    start_line: int
    end_line: int
    docstring: Optional[str] = None
    module: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

@dataclass
class CodeClass:
    """Represents a class in code"""
    name: str
    language: str
    start_line: int
    end_line: int
    docstring: Optional[str] = None
    module: Optional[str] = None
    methods: List[str] = None
    
    def __post_init__(self):
        if self.methods is None:
            self.methods = []
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

@dataclass
class CodeModule:
    """Represents a module/file"""
    name: str
    path: str
    language: str
    functions: List[CodeFunction]
    classes: List[CodeClass]
    imports: List[str]
    exports: List[str]
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'name': self.name,
            'path': self.path,
            'language': self.language,
            'functions': [f.to_dict() for f in self.functions],
            'classes': [c.to_dict() for c in self.classes],
            'imports': self.imports,
            'exports': self.exports
        }

@dataclass
class CodeAnalysis:
    """Complete analysis of a codebase"""
    id: str
    modules: List[CodeModule]
    architecture: Optional[str] = None
    dependencies: Optional[Dict[str, Any]] = None
    function_explanations: Optional[Dict[str, str]] = None
    created_at: str = None
    
    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())
        if not self.created_at:
            self.created_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'modules': [m.to_dict() for m in self.modules],
            'architecture': self.architecture,
            'dependencies': self.dependencies,
            'function_explanations': self.function_explanations,
            'created_at': self.created_at
        }
    
    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2)
