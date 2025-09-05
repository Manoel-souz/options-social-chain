import logging
import os

_level = os.getenv("LOG_LEVEL", "INFO").upper()
logging.basicConfig(
	level=_level,
	format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)

logger = logging.getLogger("socialchain")
