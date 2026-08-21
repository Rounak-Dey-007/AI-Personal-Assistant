import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("Groq_API")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

print("Calling Groq...")

response = client.responses.create(
    model="openai/gpt-oss-20b",
    input="What is the capital of India?",
    max_output_tokens=100
)

print("Response received!")
print(response.output_text)