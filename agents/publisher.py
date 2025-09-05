from typing import Dict
from datetime import datetime

from tenacity import retry, stop_after_attempt, wait_exponential

from core.clients.linkedin import LinkedInClient
from core.clients.facebook import FacebookClient
from core.clients.instagram import InstagramClient
from core.logging import logger


class PublisherAgent:
	def __init__(self, li_token: str | None = None, fb_token: str | None = None, ig_token: str | None = None) -> None:
		self.linkedin = LinkedInClient(li_token)
		self.facebook = FacebookClient(fb_token)
		self.instagram = InstagramClient(ig_token)

	@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=10))
	def publish(self, post: Dict) -> Dict:
		network = post.get("network")
		text = post.get("text", "")
		logger.info("Publicando em %s", network)
		if network == "linkedin":
			return self.linkedin.publish_text(text)
		if network == "facebook":
			return self.facebook.publish_text("placeholder_page", text)
		if network == "instagram":
			return self.instagram.publish_media("placeholder_biz", "https://example.com/placeholder.jpg", text)
		raise ValueError("Rede social não suportada")
