def generate_answer(query, results):
    context = " ".join([r["text"] for r in results])

    sentences = context.split(".")

    best_match = ""

    for sentence in sentences:
        if any(word.lower() in sentence.lower() for word in query.split()):
            best_match = sentence.strip()
            break

    if not best_match:
        best_match = sentences[0].strip()

    score = len(results) * 30

    answer = f"""
Answer:
{best_match}.

Relevance Score: {score}%
"""
    return answer