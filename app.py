from flask import Flask, request, jsonify
from utils.embeddings import get_embedding
from utils.chunking import chunk_text
from utils.vector_store import store_chunks, search
from utils.rag_pipeline import generate_answer
import PyPDF2

app = Flask(__name__)

# Load sample document initially
def load_sample():
    with open("data/sample_doc.txt", "r") as f:
        return f.read()

# PDF reader
def load_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# Process document
def process_text(text):
    chunks = chunk_text(text)

    chunk_data = []
    for chunk in chunks:
        embedding = get_embedding(chunk)
        chunk_data.append({
            "text": chunk,
            "embedding": embedding
        })

    store_chunks(chunk_data)

# Initialize with sample
process_text(load_sample())

@app.route("/")
def home():
    return "AI Chatbot Running!"

# Upload PDF
@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    text = load_pdf(file)

    process_text(text)

    return jsonify({"message": "Document uploaded successfully"})

# Ask question
@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    query = data.get("query")

    query_embedding = get_embedding(query)
    results = search(query_embedding)

    response = generate_answer(query, results)

    return jsonify({"response": response})
def load_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    
    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content

    return text

if __name__ == "__main__":
    app.run(debug=True)