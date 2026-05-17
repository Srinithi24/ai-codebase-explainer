import os
import re
from typing import List
from .base_parser import BaseParser, Module, CodeElement

class JavaParser(BaseParser):
    """Parser for Java files"""
    
    supported_extensions = ['.java']
    
    def parse_file(self, file_path: str) -> Module:
        """Parse a Java file"""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return self.parse_content(content, file_path)
    
    def parse_content(self, content: str, file_path: str = None) -> Module:
        """Parse Java content using regex patterns (simplified)"""
        
        functions = self._extract_methods(content)
        classes = self._extract_classes(content)
        imports = self._extract_imports(content)
        exports = self._extract_classes_for_export(content)
        
        return Module(
            name=os.path.basename(file_path) if file_path else 'unknown',
            path=file_path or 'unknown',
            language='java',
            functions=functions,
            classes=classes,
            imports=imports,
            exports=exports,
            raw_ast={'type': 'java_regex_parse'}
        )
    
    def _extract_methods(self, content: str) -> List[CodeElement]:
        """Extract method definitions"""
        methods = []
        
        pattern = r'(?:public|private|protected|static)?\s+(?:static)?\s+(?:\w+\s+)*?(\w+)\s*\([^)]*\)\s*(?:throws\s+\w+)?\s*\{'
        
        for match in re.finditer(pattern, content):
            line_num = content[:match.start()].count('\n') + 1
            methods.append(CodeElement(
                name=match.group(1),
                type='method',
                start_line=line_num,
                end_line=line_num
            ))
        
        return methods
    
    def _extract_classes(self, content: str) -> List[CodeElement]:
        """Extract class definitions"""
        classes = []
        
        pattern = r'(?:public\s+)?class\s+(\w+)'
        for match in re.finditer(pattern, content):
            line_num = content[:match.start()].count('\n') + 1
            classes.append(CodeElement(
                name=match.group(1),
                type='class',
                start_line=line_num,
                end_line=line_num
            ))
        
        return classes
    
    def _extract_classes_for_export(self, content: str) -> List[str]:
        """Extract public classes for export"""
        exports = []
        pattern = r'public\s+class\s+(\w+)'
        for match in re.finditer(pattern, content):
            exports.append(match.group(1))
        return exports
    
    def _extract_imports(self, content: str) -> List[str]:
        """Extract import statements"""
        imports = []
        pattern = r'import\s+(?:static\s+)?(?:[a-zA-Z0-9_.]+\.)*([a-zA-Z0-9_*]+)'
        for match in re.finditer(pattern, content):
            imports.append(match.group(1))
        return list(set(imports))
    
    def get_language(self) -> str:
        return 'java'
