from pypdf import PdfReader

pdf_path = r"C:\Python_Workouts\AI_Projects\customer_datasets\Bank_Account_information.pdf"
reader = PdfReader(pdf_path)

print("Number of pages:", len(reader.pages))

first_page_text = reader.pages[0].extract_text()
print(first_page_text[:10])

pages = []
chunks = []

for page_number, page in enumerate(reader.pages, start=1):
    page_text = page.extract_text()
    words = page_text.split()

    print(f"Page {page_number}: {len(words)} words")
    print(f"Page {page_number}: {len(page_text)} characters")
    pages.append({"page": page_number, "text": page_text})

    print("Pages saved:", len(pages))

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
    