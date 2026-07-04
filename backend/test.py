import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

print("Current folder:", os.getcwd())
print("Dotenv loaded:", True)
print("API Key:", os.getenv("GROQ_API_KEY"))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

try:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": "Hello"
            }
        ]
    )

    print("SUCCESS")
    print(response.choices[0].message.content)

except Exception as e:
    import traceback
    traceback.print_exc()