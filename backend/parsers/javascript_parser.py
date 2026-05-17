import os
import re
from typing import List
from .base_parser import BaseParser, Module, CodeElement

class JavaScriptParser(BaseParser):
    """Parser for JavaScript/TypeScript files"""
    
    supported_extensions = ['.js', '.ts', '.jsx', '.tsx']
    
    def parse_file(self, file_path: str) -> Module:
        """Parse a JavaScript file"""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return self.parse_content(content, file_path)
    
    def parse_content(self, content: str, file_path: str = None) -> Module:
        """Parse JavaScript content using regex patterns (simplified)"""
        
        functions = self._extract_functions(content)
        classes = self._extract_classes(content)
        imports = self._extract_imports(content)
        exports = self._extract_exports(content)
        
        return Module(
            name=os.path.basename(file_path) if file_path else 'unknown',
            path=file_path or 'unknown',
            language='javascript',
            functions=functions,
            classes=classes,
            imports=imports,
            exports=exports,
            raw_ast={'type': 'js_regex_parse'}
        )
    
    def _extract_functions(self, content: str) -> List[CodeElement]:
        """Extract function definitions"""
        functions = []
        
        patterns = [
            r'function\s+(\w+)\s*\(',
            r'const\s+(\w+)\s*=\s*(?:async\s*)?\(',
            r'let\s+(\w+)\s*=\s*(?:async\s*)?\(',
            r'(?:async\s+)?function\*\s+(\w+)\s*\('
        ]
        
        for pattern in patterns:
            for match in re.finditer(pattern, content):
                line_num = content[:match.start()].count('\n') + 1
                functions.append(CodeElement(
                    name=match.group(1),
                    type='function',
                    start_line=line_num,
                    end_line=line_num
                ))
        
        return functions
    
    def _extract_classes(self, content: str) -> List[CodeElement]:
        """Extract class definitions"""
        classes = []
        
        pattern = r'class\s+(\w+)'
        for match in re.finditer(pattern, content):
            line_num = content[:match.start()].count('\n') + 1
            classes.append(CodeElement(
                name=match.group(1),
                type='class',
                start_line=line_num,
                end_line=line_num
            ))
        
        return classes
    
    def _extract_imports(self, content: str) -> List[str]:
        """Extract import statements"""
        imports = []
        
        patterns = [
            r'import\s+.*?\s+from\s+[\'"]([^\'"]+)[\'"]',
            r'require\s*\(\s*[\'"]([^\'"]+)[\'"]\s*\)'
        ]
        
        for pattern in patterns:
            for match in re.finditer(pattern, content):
                imports.append(match.group(1))
        
        return list(set(imports))
    
    def _extract_exports(self, content: str) -> List[str]:
        """Extract exports"""
        exports = []
        
        patterns = [
            r'export\s+(?:default\s+)?(?:class|function|const|let|var)\s+(\w+)',
            r'exports?\s*\.\s*(\w+)\s*='
        ]
        
        for pattern in patterns:
            for match in re.finditer(pattern, content):
                exports.append(match.group(1))
        
        return list(set(exports))
    
    def get_language(self) -> str:
        return 'javascript'
