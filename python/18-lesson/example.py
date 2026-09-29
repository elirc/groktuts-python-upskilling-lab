import logging
import os

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

env = os.getenv("ENV", "dev")
logger.info(f"App started in {env} mode")
