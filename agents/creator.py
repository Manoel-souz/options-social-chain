from typing import Dict

from core.llm import LLMClient


class CreatorAgent:
	def __init__(self) -> None:
		self.llm = LLMClient()

	def generate_social_copies(self, brief: str) -> Dict[str, str]:
		return self.llm.generate_copies(brief)
