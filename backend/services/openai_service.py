import os
import json
from typing import Dict, Any, Optional
import openai

class OpenAIService:
    """Service for OpenAI API interactions"""
    
    def __init__(self):
        self.api_key = os.getenv('OPENAI_API_KEY')
        self.model = os.getenv('OPENAI_MODEL', 'gpt-4')
        openai.api_key = self.api_key
    
    def explain_architecture(self, modules_info: Dict[str, Any]) -> str:
        """Generate architecture explanation"""
        
        prompt = f"""
Analyze the following codebase structure and provide a comprehensive architecture overview:

Modules: {json.dumps(modules_info, indent=2)}

Please provide:
1. High-level architecture overview (2-3 sentences)
2. Main components and their responsibilities
3. Key design patterns observed
4. Data flow between major components

Keep the explanation concise and suitable for onboarding new developers.
"""
        
        return self._call_openai(prompt)
    
    def explain_dependencies(self, modules_info: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze and explain module dependencies"""
        
        prompt = f"""
Analyze the following codebase modules and identify dependencies:

Modules: {json.dumps(modules_info, indent=2)}

Provide a JSON response with:
{{
    "module_dependencies": {{"module1": ["module2", "module3"], ...}},
    "external_dependencies": [...],
    "circular_dependencies": [...],
    "dependency_notes": "Any important observations"
}}
"""
        
        response = self._call_openai(prompt)
        
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            return {"raw_analysis": response}
    
    def explain_function(self, function_name: str, function_info: Dict[str, Any], context: str = "") -> str:
        """Explain what a specific function does"""
        
        prompt = f"""
Explain the following function in simple terms suitable for a new developer:

Function: {function_name}
Info: {json.dumps(function_info, indent=2)}
Context: {context}

Provide:
1. What the function does (1-2 sentences)
2. Key parameters and their purpose
3. What it returns/outputs
4. Any important side effects

Keep it concise and clear.
"""
        
        return self._call_openai(prompt)
    
    def _call_openai(self, prompt: str) -> str:
        """Make a call to OpenAI API"""
        
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert code analyzer helping developers understand codebases. Be concise, clear, and focus on practical insights."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error calling OpenAI API: {str(e)}"
