# pip install openai
import os
from openai import OpenAI

client = OpenAI(base_url="https://cabinet.richat.ru/api/v1", api_key=os.environ["RICHAT_API_KEY"])
stream = client.chat.completions.create(
    model="anthropic/claude-haiku-5.5",
    messages=[{"role": "user", "content": "Напиши короткое приветствие клиенту."}],
    stream=True,
)
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
