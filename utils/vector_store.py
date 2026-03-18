store = []

def store_chunks(chunks):
    global store
    store = chunks

def cosine_similarity(a, b):
    dot = sum(i*j for i, j in zip(a, b))
    norm_a = sum(i*i for i in a) ** 0.5
    norm_b = sum(i*i for i in b) ** 0.5
    return dot / (norm_a * norm_b)

def search(query_embedding):
    scored = []

    for chunk in store:
        score = cosine_similarity(query_embedding, chunk["embedding"])
        scored.append((score, chunk["text"]))

    scored.sort(reverse=True, key=lambda x: x[0])

    return [{"text": t} for _, t in scored[:3]]