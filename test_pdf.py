"""from app.services.pdf_loader import extract_text_from_pdf

pdf_path = "data/raw/IndianFlightdata - Sheet1.pdf"
text = extract_text_from_pdf(pdf_path)          # this is for changing pdf to text

print(text[:1000])"""


"""from app.services.pdf_loader import extract_text_from_pdf
from app.services.text_splitter import split_text_into_chunks

pdf_path = "data/raw/IndianFlightdata - Sheet1.pdf"

text = extract_text_from_pdf(pdf_path)
chunks = split_text_into_chunks(text)

print(f"Total chunks: {len(chunks)}\n")          # this for changing big text to small chuncks

print("---- CHUNK 1 ----")
print(chunks[0])

print("\n---- CHUNK 2 ----")
print(chunks[1])"""


"""from app.services.pdf_loader import extract_text_from_pdf
from app.services.text_splitter import split_text_into_chunks
from app.services.embeddings import generate_embeddings

pdf_path = "data/raw/IndianFlightdata - Sheet1.pdf"

text = extract_text_from_pdf(pdf_path)
chunks = split_text_into_chunks(text)               #this is for openai it was littel costly so i am using local embeddings.

embeddings = generate_embeddings(chunks)

print(f"Number of chunks: {len(chunks)}")
print(f"Embedding vector length: {len(embeddings[0])}")"""


"""from app.services.pdf_loader import extract_text_from_pdf  # this is for local embeddings text converted to embedings.
from app.services.text_splitter import split_text_into_chunks
from app.services.embeddings import generate_embeddings

pdf_path = "data/raw/IndianFlightdata - Sheet1.pdf"

text = extract_text_from_pdf(pdf_path)
chunks = split_text_into_chunks(text)

embeddings = generate_embeddings(chunks)

print(f"Number of chunks: {len(chunks)}")
print(f"Embedding vector length: {len(embeddings[0])}")"""


"""from app.services.pdf_loader import extract_text_from_pdf   ### this code is to save the embeding in FAISS.
from app.services.text_splitter import split_text_into_chunks
from app.services.embeddings import generate_embeddings
from app.services.vector_store import build_faiss_index, search_index

pdf_path = "data/raw/IndianFlightdata - Sheet1.pdf"

# 1. Load + chunk
text = extract_text_from_pdf(pdf_path)
chunks = split_text_into_chunks(text)

# 2. Embed
embeddings = generate_embeddings(chunks)

# 3. Build FAISS index (run once)
build_faiss_index(embeddings, chunks)

# 4. Test retrieval
query = "What is the flight price?"
query_embedding = generate_embeddings([query])[0]

results = search_index(query_embedding, top_k=3)

print("\n--- Top Retrieved Chunks ---\n")
for i, chunk in enumerate(results, 1):
    print(f"Result {i}:\n{chunk}\n")"""


from app.services.rag_chain import rag_answer

question = "What is the flight price?"

response = rag_answer(question)

print("\nQUESTION:")
print(response["question"])

print("\nRETRIEVED CONTEXT:")
for i, chunk in enumerate(response["context"], 1):
    print(f"\nChunk {i}:\n{chunk}")

print("\nPROMPT SENT TO LLM:")
print(response["prompt"])

print("\nANSWER:")
print(response["answer"])
