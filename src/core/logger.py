from loguru import logger
import sys
import os

LOG_PATH = os.path.join("storage", "logs", "synapse.log")
os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

logger.remove()
logger.add(sys.stderr, format="<white>{time:HH:mm:ss}</white> | <level>{level: <8}</level> | <cyan>{name}</cyan> - <level>{message}</level>", colorize=True)
logger.add(LOG_PATH, rotation="10 MB", retention="7 days")

def get_logger(module_name):
    return logger.bind(name=module_name)
