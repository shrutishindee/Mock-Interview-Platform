from typing import TypeVar

from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

load_dotenv()
client = Groq()

MODEL = "openai/gpt-oss-20b"
T = TypeVar("T", bound=BaseModel)


def extract_structured(model_cls: type[T], system_prompt: str, text: str) -> T:
    """Single place for model calls: send text, get back a validated Pydantic object."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text},
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": model_cls.__name__,
                "strict": True,
                "schema": model_cls.model_json_schema(),
            },
        },
    )
    return model_cls.model_validate_json(response.choices[0].message.content)
