from typing import Dict


class FacebookClient:
	def __init__(self, access_token: str | None = None) -> None:
		self.access_token = access_token

	def publish_text(self, page_id: str, text: str) -> Dict:
		# TODO: implementar chamada real
		return {"id": "fb_post_123", "page_id": page_id, "text": text}
