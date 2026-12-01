def split_text(text, chunk_size, overlap):
    if not 0 <= overlap < chunk_size:
        raise ValueError("overlap must be smaller than chunk_size and not be negative")

    step = chunk_size - overlap

    chunks = [
        text[i:i + chunk_size]
        for i in range(0, len(text), step)
        if i == 0 or i + overlap < len(text)
        ]

    return chunks

if __name__ == "__main__":

    print(split_text("abcdefghij", 4, 1))   # ['abcd', 'defg', 'ghij']
    print(split_text("abcdefghij", 4, 0))   # ['abcd', 'efgh', 'ij']
    print(split_text("abcdefghij", 5, 2))   # ['abcde', 'defgh', 'ghij']
    print(split_text("abcdefghijkl", 5, 2))
    # print(split_text("abcdefghij", 4, -2))
    # print(split_text("abc", 4, 5))