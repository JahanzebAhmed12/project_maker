rag-research-assistant/
│
├── backend/
│   ├── app/
│   │   ├── main.py                # FastAPI entry point
│   │   │
│   │   ├── api/                   # HTTP routes
│   │   │   ├── ingest.py          # PDF ingestion endpoint
│   │   │   └── query.py           # RAG query endpoint
│   │   │
│   │   ├── services/              # Core logic
│   │   │   ├── pdf_parser.py      # PDF → text
│   │   │   ├── chunker.py         # Text chunking logic
│   │   │   ├── embeddings.py      # Embedding generation
│   │   │   ├── vector_store.py    # Pinecone operations
│   │   │   └── rag_pipeline.py    # Retrieval + LLM
│   │   │
│   │   ├── prompts/
│   │   │   └── research_prompt.txt
│   │   │
│   │   ├── models/
│   │   │   └── schemas.py         # Pydantic models
│   │   │
│   │   └── config.py              # API keys, settings
│   │
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── streamlit_app.py           # Streamlit UI
│   └── requirements.txt
│
├── data/
│   └── samples/                   # Optional PDFs
│
├── docs/
│   └── architecture.md
│
├── README.md
└── .gitignore
