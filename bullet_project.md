---
project_name: FastAPI Microservice
author: Backend Dev
version: 2.0.0
description: A FastAPI microservice template
---

# FastAPI Microservice - Bullet Format

- fastapi-service/
  - src/
    - __init__.py
    - main.py                    # template:fastapi_main
    - api/
      - __init__.py
      - v1/
        - __init__.py
        - users.py               # content:# User endpoints
        - items.py               # content:# Item endpoints
    - core/
      - __init__.py
      - config.py                # template:fastapi_config
      - security.py              # content:# Authentication
    - models/
      - __init__.py
      - user.py                  # template:sqlalchemy_model
    - schemas/
      - __init__.py
      - user.py                  # template:pydantic_schema
  - tests/
    - __init__.py
    - test_api.py                # content:# API tests
    - test_models.py             # content:# Model tests
  - alembic/
    - versions/
    - env.py                     # content:# Alembic config
  - .env.example                 # content:DATABASE_URL=postgresql://
  - .gitignore                   # template:python_gitignore
  - requirements.txt             # content:fastapi>=0.104.0\nsqlalchemy>=2.0.0\npython-dotenv>=1.0.0
  - pyproject.toml               # content:[tool.poetry]
  - README.md                    # template:readme
  - Dockerfile                   # content:FROM python:3.11-slim