from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class CodeElement:
    """Base class for code elements"""
    name: str
    type: str
    start_line: int
    end_line: int
    docstring: str = None
    source: str = None

@dataclass
class Module:
    """Represents a parsed module/file"""
    name: str
    path: str
    language: str
    functions: List[CodeElement]
    classes: List[CodeElement]
    imports: List[str]
    exports: List[str]
    raw_ast: Dict[str, Any] = None

class BaseParser(ABC):
    """Abstract base class for language-specific parsers"""
    
    supported_extensions = []
    
    @abstractmethod
    def parse_file(self, file_path: str) -> Module:
        """Parse a file and return Module object"""
        pass
    
    @abstractmethod
    def parse_content(self, content: str, file_path: str = None) -> Module:
        """Parse file content and return Module object"""
        pass
    
    def get_language(self) -> str:
        """Return the language this parser handles"""
        raise NotImplementedError
    
    def is_supported(self, file_path: str) -> bool:
        """Check if file extension is supported"""
        for ext in self.supported_extensions:
            if file_path.endswith(ext):
                return True
        return False
