from app.llm_utils import generator

def generate_flashcards(text):
    prompt = f"""
    Create concise flashcards (Q&A format) ONLY from the content below.

    Content:
    {text}
    """
    return generator(prompt)
