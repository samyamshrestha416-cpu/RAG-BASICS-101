from app.chunking import chunk_text
sample_text = open("data/" +__import__("os").listdir("data")[0]).read()
pieces = chunk_text(sample_text)
print("number of chunks:", len(pieces))
for i in range(len(pieces) - 1):
    print(f"--- end of chunk {i} ---")
    print(pieces[i][-60:])
    print(f"--- start of chunk {i + 1} ---")
    print(pieces[i + 1][:60])