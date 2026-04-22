from openai import OpenAI
from db import collection

client = OpenAI(api_key="YOUR_OPENAI_API_KEY")


def query_rag(question):
    results = collection.query(
        query_texts=[question],
        n_results=5
    )

    context = "\n\n".join(results["documents"][0])

    prompt = f"""
You are a company assistant.
Use ONLY the context below.

Context:
{context}

Question:
{question}

Answer clearly:
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content