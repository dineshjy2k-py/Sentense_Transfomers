#############################################################
# BASIC QUERY REWRITE CODE
#############################################################
def rewrite_query(question):
    question = question.strip().lower()
    replacements = {
        "intrest": "interest",
        "eligiblity": "eligibility",
        "repaymnt": "repayment"
    }
    for wrong_word, correct_word in replacements.items():
        question = question.replace(
            wrong_word,
            correct_word
        )
    return question

question = input("Enter your banking question: ")
rewritten_question = rewrite_query(question)
print("Original question:", question)
print("Rewritten question:", rewritten_question)
#############################################################