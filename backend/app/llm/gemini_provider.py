from google import genai

from app.config import settings
from app.llm.base import LLMProvider


class GeminiProvider(LLMProvider):
    def __init__(self):
        self.client = genai.Client(api_key=settings.GOOGLE_API_KEY)

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=settings.GOOGLE_MODEL,
            contents=prompt,
        )

        return response.text
