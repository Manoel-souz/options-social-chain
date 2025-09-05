from typing import Dict


class ImageMakerAgent:
	def generate_images(self, prompt: str) -> Dict[str, str]:
		# TODO: integrar com gerador de imagens + upload cloudinary
		base = "https://picsum.photos"
		return {
			"1x1": f"{base}/800/800?random=1",
			"4x5": f"{base}/800/1000?random=2",
			"16x9": f"{base}/1280/720?random=3",
		}
