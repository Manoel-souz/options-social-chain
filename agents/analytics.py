from typing import Dict


class AnalyticsAgent:
	def collect(self, post_id: int) -> Dict:
		# TODO: coletar métricas das redes sociais e salvar no DB
		return {"post_id": post_id, "impressions": 0, "engagement": 0, "ctr": 0.0}
