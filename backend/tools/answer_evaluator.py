from models import client, COMPLEX_MODEL
from prompts import EVALUATION_PROMPT


def evaluate_answer(question, answer):
    prompt = f"""
{EVALUATION_PROMPT}

Interview Question:
{question}

Candidate Answer:
{answer}
"""

    response = client.chat.completions.create(
        model=COMPLEX_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content