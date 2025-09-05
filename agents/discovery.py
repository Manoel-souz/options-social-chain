from typing import List, Dict


class DiscoveryAgent:
	def search_topics(self, query: str) -> List[Dict]:
		# TODO: integrar com APIs e scraping
		return [{"topic": query, "summary": "Resumo exemplo"}]
