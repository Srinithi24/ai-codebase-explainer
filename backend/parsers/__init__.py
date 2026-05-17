from .base_parser import BaseParser
from .python_parser import PythonParser
from .javascript_parser import JavaScriptParser
from .java_parser import JavaParser

PARSERS = {
    'python': PythonParser,
    'javascript': JavaScriptParser,
    'java': JavaParser,
}

def get_parser(language):
    """Get parser for specified language"""
    parser_class = PARSERS.get(language.lower())
    if not parser_class:
        raise ValueError(f"Unsupported language: {language}")
    return parser_class()

__all__ = ['BaseParser', 'PythonParser', 'JavaScriptParser', 'JavaParser', 'get_parser']
