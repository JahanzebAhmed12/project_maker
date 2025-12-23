---
project_name: MyAwesomeProject
author: Developer
version: 1.0.0
description: A Python project generated from markdown
license: MIT
install_command: pip install -r requirements.txt
---

# Project Structure

- ${project_name}/
  - src/
    - __init__.py           # content:__version__ = "${version}"
    - main.py               # template:python_module
    - utils/
      - __init__.py
      - helpers.py          # content:# Helper functions
      - validators.py
    - models/
      - user.py             # template:python_class vars:class_name:User
  - tests/
    - __init__.py
    - test_main.py          # content:# Test cases
    - test_utils/
      - test_helpers.py
  - docs/
    - index.md
    - api.md
  - config/
    - settings.yaml
  - scripts/
    - setup.py
    - deploy.sh
  - data/
    - raw/
    - processed/
  - .env.example
  - .gitignore
  - README.md               # template:readme
  - requirements.txt        # content:click>=8.0.0\ncolorama>=0.4.0
  - pyproject.toml
  - LICENSE