from .llm_utils import generator

def generate_quiz(text, num_questions=5):
    prompt = f"""
    Create {num_questions} multiple choice questions ONLY from the content below.
    Each question should have 4 options and mark the correct answer.

    Content:
    {text}
    """
    return generator(prompt)
