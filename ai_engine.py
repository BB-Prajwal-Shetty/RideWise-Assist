
import requests
from policy_search import search_policies

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:1.5b"


def ask_ai(prompt):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.1
            }
        },
        timeout=120
    )

    response.raise_for_status()
    return response.json()["response"]


def answer_policy_question(question):

    results = search_policies(question, top_k=5)

    if not results:
        return "I couldn't find relevant information in the RideWise policy documents."

    context = ""

    for score, file_name, chunk in results:
        context += f"\nSOURCE: {file_name}\n"
        context += chunk + "\n"

    prompt = f"""
You are RideWise Mobility's official policy assistant.

Answer the customer's question using ONLY the policy information below.

RULES:
1. Do not invent fees, rules, or policy conditions.
2. If information is missing, clearly say so.
3. Give a simple and direct answer.
4. Mention the source document names.
5. If two policies provide related information, combine them accurately.

POLICY INFORMATION:
{context}

CUSTOMER QUESTION:
{question}

ANSWER:
"""

    return ask_ai(prompt)


if __name__ == "__main__":

    question = input("Ask RideWise AI: ")

    answer = answer_policy_question(question)

    print("\nRideWise AI Answer:")
    print(answer)
