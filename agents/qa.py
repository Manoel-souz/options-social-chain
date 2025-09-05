from typing import Dict, List

MAX_LENGTHS = {
	"linkedin": 3000,
	"facebook": 63206,
	"instagram": 2200,
}


class QAAgent:
	def review(self, content: Dict) -> Dict:
		issues: List[str] = []
		for network, text in content.items():
			limit = MAX_LENGTHS.get(network, 3000)
			if len(text) > limit:
				issues.append(f"{network}: excede {limit} caracteres")
		# TODO: validar hashtags, claims, tom com diretrizes
		approved = len(issues) == 0
		return {"approved": approved, "issues": issues}
