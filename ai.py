import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_answer(question, research_data):

    context = ""
    for item in research_data:
        context += f"{item['title']} - {item['body']}\n"

    prompt = f"""
Use the research information below to answer the question accurately.

Research:
{context}

Question:
{question}

Provide a clear answer and cite sources if possible.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]