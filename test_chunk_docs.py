from chunk_docs import chunk_docs

def make_docs(tmp_path):
    (tmp_path / "a.md").write_text("x" * 1000, encoding="utf-8")
    (tmp_path / "b.md").write_text("x" * 1500, encoding="utf-8")

def test_total_chunks(tmp_path):
    make_docs(tmp_path)
    total_chunks, _, _ = chunk_docs(tmp_path)
    assert total_chunks == 3

def test_avg_length(tmp_path):
    make_docs(tmp_path)
    _, avg_length, _ = chunk_docs(tmp_path)
    assert avg_length == 900

def test_largest_files(tmp_path):
    make_docs(tmp_path)
    _, _, largest_files = chunk_docs(tmp_path)
    assert largest_files == [("b.md", 2), ("a.md", 1)]

def test_empty_folder(tmp_path):
    total_chunks, avg_length, largest_files = chunk_docs(tmp_path)
    assert total_chunks == 0
    assert avg_length == 0
    assert largest_files == []