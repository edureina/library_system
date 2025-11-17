import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://models.github.ai/inference",  # ✅ Correct endpoint
    api_key=os.getenv("OPENAI_API_KEY"),
)

response = client.chat.completions.create(
    model="gpt-4o-mini",  # you can also try "phi-3", "mistral", etc.
    messages=[
        {"role": "user", "content": "How does Adele answer phone?"}
    ],
)

print(response.choices[0].message.content)

print(dir(client))

embeddings_response = client.embeddings.create(
    model="openai/text-embedding-3-small",
    dimensions=1536,
    input="A big dog",
)
embedding = embeddings_response.data[0].embedding

# print(len(embedding))
# print(embedding)

# vector_module = sum(a**2 for a in embedding)
# print(vector_module)
# print(vector_module**(0.5))

embeddings_response2 =  client.embeddings.create(
    model="openai/text-embedding-3-small",
    dimensions=1536,
    input="cat in spanish"
)
embedding2 = embeddings_response2.data[0].embedding

embeddings_response3 =  client.embeddings.create(
    model="openai/text-embedding-3-small",
    dimensions=1536,
    input="gato"
)
embedding3 = embeddings_response3.data[0].embedding


def calcular_modulo(vector: list[float]):
    return sum( (a**2 for a in vector)) ** 0.5

def product_escalar(v: list[float], u: list[float]):
    return sum((a * b) for a, b in zip(v, u))


print(f"dog - cat: {product_escalar(embedding, embedding2)}")

print ( product_escalar(embedding, embedding2) / ( calcular_modulo(embedding) * calcular_modulo(embedding2) ) )

print(f"dog - wolf: {product_escalar(embedding, embedding3)}")

print(f"cat - wolf: {product_escalar(embedding2, embedding3)}")

print(f"wolf - cat: {product_escalar(embedding3, embedding2)}")