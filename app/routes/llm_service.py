from litellm import completion
from app.core.config import Config
from prompt.system_prompt import SYSTEM_PROMPT

def generate_response(prompt: str):

    response = completion(
        model=Config.MODEL_NAME,
        api_key=Config.GEMINI_API_KEY,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
        max_tokens=1024
    )

    return response.choices[0].message.content