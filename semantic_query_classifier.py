from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

topic_descriptions = {
    "eligibility": "Loan eligibility requirements and applicant qualifications",
    "interest_rate": "Loan interest rates and borrowing costs",
    "tenure": "Loan repayment duration and maturity period"
}

topic_names = list(topic_descriptions.keys())

topic_texts = list(topic_descriptions.values())

# Generate topic embeddings
topic_embeddings = model.encode(topic_texts)

# Customer question
user_question = input("Enter your banking question: ")

# Generate query embedding
query_embedding = model.encode(user_question)

# Compare similarities
similarities = model.similarity(
    query_embedding,
    topic_embeddings
)

# Find best matching topic
best_match_index = similarities.argmax().item()

best_topic = topic_names[best_match_index]

print("Similarity scores:", similarities)

print("Detected topic:", best_topic)