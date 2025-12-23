---
project_name: RAG Research Assistant
author: AI Developer
version: 1.0.0
description: A RAG-based research assistant
---

# RAG Research Assistant - Tree Format

rag-research-assistant/
|
|-- backend/
|   |-- app/
|   |   |-- main.py                # FastAPI entry point
|   |   |
|   |   |-- api/                   # HTTP routes
|   |   |   |-- ingest.py          # PDF ingestion endpoint
|   |   |   |-- query.py           # RAG query endpoint
|   |   |
|   |   |-- services/              # Core logic
|   |   |   |-- pdf_parser.py      # PDF -> text
|   |   |   |-- chunker.py         # Text chunking logic
|   |   |
|   |   |-- models/
|   |       |-- schemas.py         # Pydantic models
|   |
|   |-- requirements.txt           # content:fastapi>=0.104.0\nuvicorn>=0.24.0
|   |-- .env.example              # content:OPENAI_API_KEY=your_key
|
|-- frontend/
|   |-- streamlit_app.py          # content:import streamlit as st
|   |-- requirements.txt          # content:streamlit>=1.28.0
|
|-- data/
|   |-- samples/                  # Sample PDFs
|
|-- docs/
|   |-- architecture.md           # content:# Architecture
|
|-- README.md                    # template:readme
|-- .gitignore                   # template:python_gitignore