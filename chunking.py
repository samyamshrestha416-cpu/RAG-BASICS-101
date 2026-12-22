def chunk_text(text:str, chunk_size: int =200, overlap: int = 40) ->list[str]:
    assert chunk_size>overlap
    chunks: list[str] = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        piece = text[start:end]
        piece = piece.strip()
        if piece:
            chunks.append(piece)
        start += chunk_size - overlap
    return chunks