from typing import Dict


class LinkedInClient:
	def __init__(self, access_token: str | None = None) -> None:
		self.access_token = access_token

	def publish_text(self, text: str) -> Dict:
		# TODO: implementar chamada real
		return {"id": "lnkd_post_123", "text": text}
