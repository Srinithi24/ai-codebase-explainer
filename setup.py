#!/usr/bin/env python
"""Project setup script"""
import os
import sys

def create_directories():
    """Create project directory structure"""
    directories = [
        'backend/parsers',
        'backend/models',
        'backend/services',
        'backend/routes',
        'frontend/src',
        'frontend/src/components',
        'frontend/src/services',
        'frontend/public',
        'cache',
        'uploads',
        'results'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created {directory}")

def create_empty_files():
    """Create empty __init__.py files for Python packages"""
    init_files = [
        'backend/__init__.py',
        'backend/parsers/__init__.py',
        'backend/models/__init__.py',
        'backend/services/__init__.py',
        'backend/routes/__init__.py',
    ]
    
    for file_path in init_files:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        if not os.path.exists(file_path):
            open(file_path, 'a').close()
            print(f"✓ Created {file_path}")

if __name__ == '__main__':
    print("Setting up AI Codebase Explainer project structure...")
    create_directories()
    create_empty_files()
    print("\n✓ Project structure created successfully!")
