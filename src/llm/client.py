from typing import Optional
from loguru import logger
from anthropic import Anthropic, AsyncAnthropic

from src.config import settings


class LLMClient:
    def __init__(self):
        self.api_key = settings.anthropic_api_key
        if not self.api_key:
            logger.warning("ANTHROPIC_API_KEY not set - LLM features will be disabled")
            self.client = None
            self.async_client = None
        else:
            self.client = Anthropic(api_key=self.api_key)
            self.async_client = AsyncAnthropic(api_key=self.api_key)
    
    def is_available(self) -> bool:
        return self.client is not None
    
    async def generate_text(self, prompt: str, max_tokens: int = 500) -> Optional[str]:
        if not self.is_available():
            return None
        
        try:
            response = await self.async_client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=max_tokens,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.content[0].text
        except Exception as e:
            logger.error(f"LLM generation failed: {e}")
            return None


llm_client = LLMClient()
