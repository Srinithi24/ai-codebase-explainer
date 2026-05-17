import ast
import os
from typing import List
from .base_parser import BaseParser, Module, CodeElement

class PythonParser(BaseParser):
    """Parser for Python files using AST"""
    
    supported_extensions = ['.py']
    
    def parse_file(self, file_path: str) -> Module:
        """Parse a Python file"""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return self.parse_content(content, file_path)
    
    def parse_content(self, content: str, file_path: str = None) -> Module:
        """Parse Python content"""
        try:
            tree = ast.parse(content)
        except SyntaxError as e:
            return Module(
                name=os.path.basename(file_path) if file_path else 'unknown',
                path=file_path or 'unknown',
                language='python',
                functions=[],
                classes=[],
                imports=[],
                exports=[]
            )
        
        functions = []
        classes = []
        imports = []
        exports = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append(CodeElement(
                    name=node.name,
                    type='function',
                    start_line=node.lineno,
                    end_line=node.end_lineno or node.lineno,
                    docstring=ast.get_docstring(node)
                ))
            elif isinstance(node, ast.ClassDef):
                classes.append(CodeElement(
                    name=node.name,
                    type='class',
                    start_line=node.lineno,
                    end_line=node.end_lineno or node.lineno,
                    docstring=ast.get_docstring(node)
                ))
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.append(alias.name)
                else:
                    imports.append(node.module or '')
        
        for item in tree.body:
            if isinstance(item, ast.FunctionDef) and not item.name.startswith('_'):
                exports.append(item.name)
            elif isinstance(item, ast.ClassDef) and not item.name.startswith('_'):
                exports.append(item.name)
        
        return Module(
            name=os.path.basename(file_path) if file_path else 'unknown',
            path=file_path or 'unknown',
            language='python',
            functions=functions,
            classes=classes,
            imports=list(set(imports)),
            exports=exports,
            raw_ast={'type': 'python_ast'}
        )
    
    def get_language(self) -> str:
        return 'python'
