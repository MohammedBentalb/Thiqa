import logging
from logging.handlers import RotatingFileHandler
from app.core.config import LOG_DIR_PATH, MAX_ERROR_FILE_LOOG_FILE_BYTES

def fileLogger(filename: str):
    logger = logging.getLogger(f"file.{filename}")
    if not logger.handlers:
        LOG_DIR_PATH .mkdir(parents=True, exist_ok=True)
        handler = RotatingFileHandler(LOG_DIR_PATH / filename, maxBytes=MAX_ERROR_FILE_LOOG_FILE_BYTES, backupCount=3, encoding='utf-8')
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger