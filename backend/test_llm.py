from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # loads GROQ_API_KEY from your .env file

client = Groq()  # reads the key automatically

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "user", "content": "In one sentence, what does a backend developer do?"}
    ],
)

print(response.choices[0].message.content)