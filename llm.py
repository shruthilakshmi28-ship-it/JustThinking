import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def ask_llama(context, question):
    """Send context and question to Llama3 model via Ollama"""
    prompt = f"""You are an intelligent assistant.
Answer ONLY from the context below.
If answer is not present, say "Not found in document."

Context:
{context}

Question:
{question}"""
    
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]
