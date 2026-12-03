from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from chunking import split_text

app = FastAPI(title="ai-engineer-lab chunking API")


class ChunkRequest(BaseModel):
    text: str
    chunk_size: int = Field(default=1000, gt=0)
    overlap: int = Field(default=200, ge=0)


class ChunkResponse(BaseModel):
    count: int
    chunks: list[str]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chunk", response_model=ChunkResponse)
def chunk(request: ChunkRequest):
    try:
        chunks = split_text(request.text, request.chunk_size, request.overlap)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))
    return ChunkResponse(count=len(chunks), chunks=chunks)
