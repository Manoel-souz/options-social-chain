from typing import Dict
import os

try:
	from langchain_openai import ChatOpenAI
	from langchain.schema import HumanMessage
except Exception:  # pragma: no cover
	ChatOpenAI = None  # type: ignore
	HumanMessage = None  # type: ignore


class LLMClient:
	def __init__(self, model: str = "gpt-4o-mini") -> None:
		self.api_key = os.getenv("OPENAI_API_KEY")
		self.model = model
		self.enabled = bool(self.api_key and ChatOpenAI is not None and HumanMessage is not None)
		self._client = ChatOpenAI(api_key=self.api_key, model=model) if self.enabled else None

	def generate_copies(self, brief: str) -> Dict[str, str]:
		if not self.enabled:
			# Fallback simples
			return {
				"linkedin": f"[LI] {brief}",
				"facebook": f"[FB] {brief}",
				"instagram": f"[IG] {brief}",
			}
		messages = [HumanMessage(content=f"Crie textos para LinkedIn, Facebook e Instagram a partir do brief: {brief}")]
		resp = self._client(messages)
		text = resp.content if hasattr(resp, "content") else str(resp)
		# Parsing real deveria ser estruturado; simplificado aqui
		return {
			"linkedin": text,
			"facebook": text,
			"instagram": text,
		}
