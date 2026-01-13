# import os
# from groq import Groq

# GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# MODEL = "llama3-8b-8192"

# client = Groq(api_key=GROQ_API_KEY)

# def generator(prompt, system_prompt="You are a helpful tutor"):
#     response = client.chat.completions.create(
#         model=MODEL,
#         messages=[
#             {"role": "system", "content": system_prompt},
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.3
#     )
#     return response.choices[0].message.content

# def summarize_text(context):
#     prompt = f"""
#     Explain ONLY using the information below.
#     If the answer is not present, say "Not found in provided material".

#     Content:
#     {context}
#     """
#     return generator(prompt)



import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

def generator(prompt, system_prompt="You are a helpful tutor"):
    payload = {
        "model": MODEL,
        "prompt": f"""
{system_prompt}

IMPORTANT RULES:
- Answer ONLY using the provided context
- Include source citations in brackets
- If information is missing, say: "Not found in provided material"

User Question:
{prompt}
""",
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    if response.status_code != 200:
        raise RuntimeError("Ollama server not running")
    return response.json()["response"]

def summarize_text_with_sources(chunks_with_sources):
    context = "\n".join([f"{c['content']}\n(Source: {c['source']})" for c in chunks_with_sources])
    prompt = f"Explain the following content in simple terms:\n{context}"
    return generator(prompt)

def generate_quiz(chunks_with_sources, num_questions=5):
    context = "\n".join([f"{c['content']}\n(Source: {c['source']})" for c in chunks_with_sources])
    prompt = f"Create {num_questions} multiple-choice questions from the content below.\n{context}"
    return generator(prompt)

def generate_flashcards(chunks_with_sources):
    context = "\n".join([f"{c['content']}\n(Source: {c['source']})" for c in chunks_with_sources])
    prompt = f"Create concise flashcards (Q&A format) from the content below.\n{context}"
    return generator(prompt)
