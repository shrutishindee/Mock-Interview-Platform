from dotenv import load_dotenv
from groq import Groq
from models import JobProfile

load_dotenv()
client = Groq()

JOB_DESCRIPTION = """
We are hiring a Backend Developer with 2+ years of experience.
You will build REST APIs using Python and FastAPI, design PostgreSQL
schemas, and deploy services with Docker. Experience with AWS is a plus,
as is knowledge of Redis. Strong communication skills are required.
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": "Extract structured information from job descriptions. "
                       "Use only information that appears in the text.",
        },
        {"role": "user", "content": JOB_DESCRIPTION},
    ],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "job_profile",
            "strict": True,
            "schema": JobProfile.model_json_schema(),
        },
    },
)

raw_text = response.choices[0].message.content
profile = JobProfile.model_validate_json(raw_text)  # checks the answer against our model

print(profile.model_dump_json(indent=2))