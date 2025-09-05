from typing import Dict


class CloudinaryClient:
	def __init__(self, cloud_name: str | None = None, api_key: str | None = None, api_secret: str | None = None) -> None:
		self.cloud_name = cloud_name
		self.api_key = api_key
		self.api_secret = api_secret

	def upload_image(self, file_path_or_url: str, folder: str = "socialchain") -> Dict:
		# TODO: integrar SDK cloudinary.uploader.upload
		return {"public_id": "sample", "secure_url": file_path_or_url, "folder": folder}
