from services.chroma_service import search_documents
from services.llm_service import generate_response


def generate_quiz(sport: str, difficulty: str):
    """
    Generate sports quiz using RAG.
    """

    # Search ChromaDB
    query = f"{sport} {difficulty} sports quiz"

    retrieved_docs = search_documents(query, top_k=5)

    context = "\n".join(retrieved_docs)

    prompt = f"""
You are an expert sports quiz generator.

Use ONLY the information provided in the context.

Do not invent facts.

Generate exactly 5 multiple-choice questions.

Sport: {sport}

Difficulty: {difficulty}

Each question must include:

Question

A.

B.

C.

D.

Correct Answer

Explanation

Context:

{context}
"""

    response = generate_response(prompt)

    return response