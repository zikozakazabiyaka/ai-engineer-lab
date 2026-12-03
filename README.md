# ai-engineer-lab

[![tests](https://github.com/zikozakazabiyaka/ai-engineer-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/zikozakazabiyaka/ai-engineer-lab/actions/workflows/tests.yml)

Learning log: small Python exercises on the way to an AI engineer portfolio. The running thread is the building blocks of a RAG service: reading documents, splitting them into chunks, and testing each step.

## What's here

- `chunking.py`: `split_text(text, chunk_size, overlap)` splits text into overlapping chunks and raises `ValueError` when `overlap` is negative or not smaller than `chunk_size`
- `chunk_docs.py`: runs `split_text` over every `.md` file in a folder and prints the total chunk count, the average chunk length and the 3 files with the most chunks
- `app.py`: FastAPI service. `POST /chunk` splits text (`text`, optional `chunk_size`, `overlap`) and returns `{count, chunks}`; invalid parameters give HTTP 422. `GET /health` is a liveness check
- `test_chunking.py`, `test_chunk_docs.py`, `test_api.py`: pytest tests (edge cases, error cases, temporary files via `tmp_path`, API through `TestClient`)
- `count_docs.py`: counts .md files in a folder (given as an argument), prints total size and the 3 largest files
- `greet.py` / `use_greet.py`: demo of `if __name__ == "__main__"` and imports
- `args_demo.py`, `check.py`: experiments with `sys.argv` and types
- `hello.py`: checks the Python interpreter

## How to run

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python chunk_docs.py /path/to/docs
```

## Run the API

```bash
python -m uvicorn app:app --reload
curl -X POST localhost:8000/chunk -H 'content-type: application/json' \
  -d '{"text": "abcdefghij", "chunk_size": 4, "overlap": 1}'
```

Interactive docs are generated automatically at `http://localhost:8000/docs`.

## Tests

```bash
python -m pytest -q
```
