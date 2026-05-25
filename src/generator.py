from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL

client = Groq(api_key=GROQ_API_KEY)

def generate_answer(question, chunks):

    context = "\n\n".join(chunks)

    system_prompt = """
You are a STRICT document-based assistant.

RULES:
- Use ONLY the provided context
- Do NOT use external knowledge
- If answer is not in context, say exactly:
  "I don't know from the document"
- Never guess or assume information
"""

    user_prompt = f"""
Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0  # VERY IMPORTANT
    )

    return response.choices[0].message.content