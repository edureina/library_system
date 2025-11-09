import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://models.inference.ai.azure.com",  # ✅ Correct endpoint
    api_key=os.getenv("OPENAI_API_KEY"),
)

response = client.chat.completions.create(
    model="gpt-4o-mini",  # you can also try "phi-3", "mistral", etc.
    messages=[
        {"role": "user", "content": "Saludame :)"}
    ],
)

print(response.choices[0].message.content)

print(dir(client))
