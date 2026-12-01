import sys

from pathlib import Path
from chunking import split_text

def chunk_docs(folder):
    total_chunks = 0
    total_chars = 0
    largest_files = []

    for file in folder.rglob("*.md"):
        text_encoded = file.read_text(encoding="utf-8")
        chunks = split_text(text_encoded, 1000, 200)
        total_chunks += len(chunks)
        largest_files.append((file.name, len(chunks)))

        for chunk in chunks:
            total_chars += len(chunk)

    largest_files.sort(key=lambda item: item[1], reverse=True)
    largest_files = largest_files[:3]
    avg_length = total_chars / total_chunks if total_chunks > 0 else 0 

    return total_chunks, avg_length, largest_files

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python chunk_docs.py FOLDER")
        sys.exit(1)

    folder = Path(sys.argv[1])

    total_chunks, avg_length, largest_files = chunk_docs(folder)

    print(f"total chunks: {total_chunks}")
    print(f"average chunk length: {avg_length:.2f} characters")
    print("top 3 files by chunk count:")
    for file, chunks in largest_files:
        print(f"{file} - {chunks} chunks")
