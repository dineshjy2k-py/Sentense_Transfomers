from pypdf import PdfReader

from sentence_transformers import SentenceTransformer

import chromadb

embedding_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

pdf_path = r"C:\Python_Workouts\AI_Projects\customer_datasets\Bank_Account_information.pdf"
reader = PdfReader(pdf_path)

print("Number of pages:", len(reader.pages))


#pages = []
chunks = []

for page_number, page in enumerate(reader.pages, start=1):
    page_text = page.extract_text()
    words = page_text.split()

    for start in range(0, len(words), 250):
        chunk_words = words[start:start + 250]
        chunk_text = " ".join(chunk_words) 
        chunks.append({
            "page": page_number,
            "text": chunk_text,
        })
        print(
            f"Page {page_number}, chunk starting at word {start}: "
            f"{len(chunk_words)} words"
        )

print("Chunks saved:", len(chunks))
print(chunks[0]["text"][:500])

sample_vector = embedding_model.encode(chunks[0]["text"])

print("Vector dimensions:", len(sample_vector))
print("First 5 values:", sample_vector[:5])

chunk_texts = [chunk["text"] for chunk in chunks]
embeddings = embedding_model.encode(chunk_texts)

print("Number of embeddings:", len(embeddings))
print("Dimensions per embedding:", len(embeddings[0]))

client = chromadb.PersistentClient(path="./chroma_mortgage_db")
collection = client.get_or_create_collection(name="mortgage_chunks")

print("Records currently in new collection:", collection.count())


ids = []
documents = []
metadatas = []

for chunk_number, chunk in enumerate(chunks, start=1):
    ids.append(f"mortgage_chunk_{chunk_number:03}")
    documents.append(chunk["text"])
    metadatas.append({
        "source": "Mortgage.pdf",
        "page": chunk["page"],
    })

embedding_vectors = embeddings.tolist()

print("IDs:", len(ids))
print("Documents:", len(documents))
print("Metadata:", len(metadatas))
print("Embedding vectors:", len(embedding_vectors))
print("First ID and metadata:", ids[0], metadatas[0])

if collection.count() == 0:
    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embedding_vectors,
        metadatas=metadatas,
    )
else:
    print("Collection already has records; skipping insertion.")

print("Records after insertion:", collection.count())


saved = collection.get(
    include=["documents", "metadatas", "embeddings"]
)

print("Stored IDs:", saved["ids"])
print("First stored metadata:", saved["metadatas"][0])
print("First stored text:", saved["documents"][0][:300])
print("First stored vector dimensions:", len(saved["embeddings"][0]))


question = "What should I compare when shopping for a mortgage?"
query_vector = embedding_model.encode(question).tolist()

results = collection.query(
    query_embeddings=[query_vector],
    n_results=2,
)

for document, metadata, distance in zip(
    results["documents"][0],
    results["metadatas"][0],
    results["distances"][0],
):
    print("Page:", metadata["page"])
    print("Distance:", distance)
    print("Matched text:", document[:300])
    print()

context = "\n\n".join(
    f"Source: {metadata['source']}, page {metadata['page']}\n{document}"
    for document, metadata in zip(
        results["documents"][0],
        results["metadatas"][0],
    )
)

print("Context for the answer:")
print(context[:1000])