# Study Assistant — CSC10014 (2026)

Smart virtual assistant for students: fees, offices and handbook questions, with a REST API, SQLite persistence, RAG over the knowledge base and a Streamlit UI.

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
pip install -e .
cp .env.example .env            # edit values; never commit .env
```

## Run
```bash
uvicorn assistant_api.main:create_app --factory --reload   # API: http://127.0.0.1:8000/docs
streamlit run ui/app.py                                    # UI:  http://localhost:8501
```

## Check
```bash
ruff check . && ruff format --check .
pytest -q
```

## Layout
| Path | Content |
|---|---|
| `src/assistant_core` | core service: router, tools, knowledge, responder |
| `src/assistant_api` | FastAPI backend |
| `ui/` | Streamlit front end |
| `data/`, `sql/`, `scripts/` | knowledge data, migrations, seed scripts |
| `tests/` | unit and API tests |
| `docs/labN/` | lab reports and worksheets |
| `labNN/` | per-lab practice and starter material |

## Workflow
Branch from `main` (`feat/...`, `fix/...`, `docs/...`), open a pull request, merge only when CI is green.
