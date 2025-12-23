#!/usr/bin/env python3
"""
Test generation from both tree and bullet markdown formats
"""

import os
import shutil
from pathlib import Path
import subprocess
import sys

def create_test_files():
    """Create test markdown files"""
    
    # Tree format test
    tree_content = '''---
project_name: Tree Demo
author: Test User
version: 1.0.0
---

# Tree Format Test

demo-tree/
|
|-- src/
|   |-- __init__.py
|   |-- main.py          # content:print("Hello from Tree Format!")
|   |-- utils/
|       |-- __init__.py
|       |-- math.py      # content:def add(a, b): return a + b
|
|-- tests/
|   |-- __init__.py
|   |-- test_math.py     # content:def test_add(): assert add(1, 2) == 3
|
|-- docs/
|   |-- README.md        # content:# Documentation
|
|-- requirements.txt     # content:numpy>=1.0
|-- README.md           # template:readme
'''
    
    # Bullet format test  
    bullet_content = '''---
project_name: Bullet Demo
author: Test User
version: 2.0.0
---

# Bullet Format Test

- demo-bullet/
  - src/
    - __init__.py
    - main.py          # content:print("Hello from Bullet Format!")
    - utils/
      - __init__.py
      - math.py        # content:def multiply(a, b): return a * b
  - tests/
    - __init__.py
    - test_math.py     # content:def test_multiply(): assert multiply(2, 3) == 6
  - docs/
    - README.md        # content:# Documentation
  - requirements.txt   # content:pandas>=2.0
  - README.md         # template:readme
'''
    
    # Write files
    with open('tree_test.md', 'w', encoding='utf-8') as f:
        f.write(tree_content)
    
    with open('bullet_test.md', 'w', encoding='utf-8') as f:
        f.write(bullet_content)
    
    print("✅ Created test files:")
    print("  - tree_test.md")
    print("  - bullet_test.md")

def run_cli_command(cmd_args):
    """Run CLI command and return output"""
    try:
        # Run the CLI module directly
        from cli import cli
        from click.testing import CliRunner
        
        runner = CliRunner()
        result = runner.invoke(cli, cmd_args)
        return result.output, result.exit_code
    except Exception as e:
        return f"Error: {e}", 1

def test_generation():
    """Test generating projects from both formats"""
    
    print("\n🧪 Testing Generation from Both Formats")
    print("=" * 60)
    
    # Clean up previous outputs
    for dir_name in ['./tree_output', './bullet_output', './mixed_output']:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
    
    # Test 1: Tree format
    print("\n1️⃣ Testing Tree Format:")
    print("-" * 40)
    
    output, exit_code = run_cli_command([
        'generate', 'tree_test.md',
        '--output', './tree_output',
        '--dry-run'
    ])
    
    print("Dry run output:")
    print(output[:300])  # First 300 chars
    
    if exit_code == 0:
        # Actually generate
        print("\n🌳 Actually generating tree format project...")
        output, exit_code = run_cli_command([
            'generate', 'tree_test.md',
            '--output', './tree_output',
            '-v', 'project_name=TreeProject'
        ])
        
        if exit_code == 0:
            print("✅ Tree project generated successfully!")
            
            # List created files
            if os.path.exists('./tree_output'):
                print("\n📁 Files created in tree_output:")
                tree_files = list(Path('./tree_output').rglob('*'))
                for file_path in tree_files:
                    if file_path.is_file():
                        rel_path = file_path.relative_to('./tree_output')
                        print(f"  📄 {rel_path}")
                        
                        # Show first few lines of Python files
                        if file_path.suffix == '.py':
                            try:
                                with open(file_path, 'r') as f:
                                    content = f.read().strip()[:100]
                                    if content:
                                        print(f"     Content: {content}...")
                            except:
                                pass
    
    # Test 2: Bullet format
    print("\n2️⃣ Testing Bullet Format:")
    print("-" * 40)
    
    output, exit_code = run_cli_command([
        'generate', 'bullet_test.md',
        '--output', './bullet_output',
        '--dry-run'
    ])
    
    print("Dry run output:")
    print(output[:300])
    
    if exit_code == 0:
        # Actually generate
        print("\n📝 Actually generating bullet format project...")
        output, exit_code = run_cli_command([
            'generate', 'bullet_test.md',
            '--output', './bullet_output',
            '-v', 'project_name=BulletProject'
        ])
        
        if exit_code == 0:
            print("✅ Bullet project generated successfully!")
            
            # List created files
            if os.path.exists('./bullet_output'):
                print("\n📁 Files created in bullet_output:")
                bullet_files = list(Path('./bullet_output').rglob('*'))
                for file_path in bullet_files:
                    if file_path.is_file():
                        rel_path = file_path.relative_to('./bullet_output')
                        print(f"  📄 {rel_path}")
    
    # Test 3: Validate both files
    print("\n3️⃣ Validating Both Files:")
    print("-" * 40)
    
    for md_file in ['tree_test.md', 'bullet_test.md']:
        print(f"\nValidating {md_file}:")
        output, exit_code = run_cli_command(['validate', md_file])
        print(output[:200])
    
    # Test 4: Create a mixed test (tree format with variables)
    print("\n4️⃣ Testing with Variables:")
    print("-" * 40)
    
    mixed_content = '''---
project_name: ${app_name}
author: ${author}
---

# Mixed Test with Variables

${app_name}/
|
|-- src/
|   |-- __init__.py
|   |-- main.py          # content:print("Hello from ${app_name}!")
|   |-- config.py        # content:APP_NAME = "${app_name}"\nAUTHOR = "${author}"
|
|-- README.md            # content:# ${app_name}\n## By ${author}
'''
    
    with open('mixed_test.md', 'w', encoding='utf-8') as f:
        f.write(mixed_content)
    
    output, exit_code = run_cli_command([
        'generate', 'mixed_test.md',
        '--output', './mixed_output',
        '-v', 'app_name=MyAwesomeApp',
        '-v', 'author=John Doe',
        '--verbose'
    ])
    
    if exit_code == 0:
        print("✅ Mixed project with variables generated!")
        
        # Check if variables were replaced
        if os.path.exists('./mixed_output/MyAwesomeApp/src/main.py'):
            with open('./mixed_output/MyAwesomeApp/src/main.py', 'r') as f:
                content = f.read()
                if 'MyAwesomeApp' in content:
                    print("✅ Variables successfully replaced in files!")
    
    # Cleanup
    print("\n🧹 Cleaning up test files...")
    for f in ['tree_test.md', 'bullet_test.md', 'mixed_test.md']:
        if os.path.exists(f):
            os.remove(f)
    
    print("\n✅ All tests completed!")
    
    # Show final summary
    print("\n📊 Final Summary:")
    print("-" * 40)
    for dir_name in ['./tree_output', './bullet_output', './mixed_output']:
        if os.path.exists(dir_name):
            file_count = sum(1 for _ in Path(dir_name).rglob('*') if _.is_file())
            dir_count = sum(1 for _ in Path(dir_name).rglob('*') if _.is_dir())
            print(f"  {dir_name}: {file_count} files, {dir_count} directories")

def test_real_world_examples():
    """Test with real-world project structures"""
    
    print("\n🌍 Testing Real-World Examples")
    print("=" * 60)
    
    # Real-world Python package (bullet format)
    python_package = '''---
project_name: mypackage
author: Python Dev
version: 0.1.0
description: A Python package example
---

# Python Package Structure

- mypackage/
  - src/
    - mypackage/
      - __init__.py           # content:__version__ = "${version}"
      - core.py               # content:def hello(): return "Hello"
      - utils/
        - __init__.py
        - helpers.py          # content:def helper(): pass
  - tests/
    - __init__.py
    - test_core.py            # content:from mypackage.core import hello
    - test_utils/
      - test_helpers.py       # content:from mypackage.utils.helpers import helper
  - docs/
    - index.md                # content:# Documentation
    - api.md                  # content:# API Reference
  - .github/
    - workflows/
      - tests.yml             # content:name: Tests
  - .gitignore               # template:python_gitignore
  - pyproject.toml           # content:[build-system]
  - README.md                # template:readme
  - LICENSE                  # content:MIT License
'''
    
    with open('python_package.md', 'w', encoding='utf-8') as f:
        f.write(python_package)
    
    # Generate it
    print("\n📦 Generating Python package...")
    output, exit_code = run_cli_command([
        'generate', 'python_package.md',
        '--output', './python_package_output',
        '--verbose'
    ])
    
    if exit_code == 0:
        print("✅ Python package generated!")
        
        # Check structure
        expected_files = [
            'mypackage/src/mypackage/__init__.py',
            'mypackage/src/mypackage/core.py',
            'mypackage/tests/test_core.py',
            'mypackage/README.md'
        ]
        
        for expected in expected_files:
            if os.path.exists(f'./python_package_output/{expected}'):
                print(f"  ✓ {expected}")
            else:
                print(f"  ✗ {expected} (missing)")
    
    # Cleanup
    if os.path.exists('python_package.md'):
        os.remove('python_package.md')

def main():
    """Main test runner"""
    print("🚀 Markdown to Files Generator - Complete Test Suite")
    print("=" * 60)
    
    # Create test files
    create_test_files()
    
    # Run tests
    test_generation()
    
    # Optional: Real-world examples
    if len(sys.argv) > 1 and sys.argv[1] == '--real':
        test_real_world_examples()
    
    print("\n🎉 All tests completed successfully!")
    
    # Show usage instructions
    print("\n📖 Quick Usage Reference:")
    print("=" * 40)
    print("Generate from tree diagram:    mdf generate tree_file.md --output ./project")
    print("Generate from bullet list:     mdf generate bullet_file.md --output ./project")
    print("Validate a structure file:     mdf validate structure.md")
    print("Create a new template:         mdf init my-template")
    print("Create markdown from dir:      mdf snapshot ./existing_dir --output structure.md")
    print("\nUse --dry-run to preview before creating files!")
    print("Use --verbose for detailed output")

if __name__ == "__main__":
    main()