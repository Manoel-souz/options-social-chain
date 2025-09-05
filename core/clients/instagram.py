from typing import Dict


class InstagramClient:
	def __init__(self, access_token: str | None = None) -> None:
		self.access_token = access_token

	def publish_media(self, business_id: str, image_url: str, caption: str) -> Dict:
		# TODO: implementar chamada real
		return {"id": "ig_post_123", "business_id": business_id, "caption": caption, "image": image_url}
