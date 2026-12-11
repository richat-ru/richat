# pip install openai
import os
from openai import OpenAI

client = OpenAI(base_url="https://cabinet.richat.ru/api/v1", api_key=os.environ["RICHAT_API_KEY"])
r = client.chat.completions.create(
    model="anthropic/claude-haiku-5.5",
    messages=[{"role": "user", "content": "Расскажи в двух предложениях, что такое API."}],
)
print(r.choices[0].message.content)
