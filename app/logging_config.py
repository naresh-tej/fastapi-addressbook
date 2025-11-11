import logging
from logging.handlers import RotatingFileHandler

logger = logging.getLogger("address_book")
logger.setLevel(logging.INFO)

formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(name)s - %(message)s")

ch = logging.StreamHandler()
ch.setFormatter(formatter)

fh = RotatingFileHandler("address_book.log", maxBytes=5*1024*1024, backupCount=3)
fh.setFormatter(formatter)

if not logger.handlers:
    logger.addHandler(ch)
    logger.addHandler(fh)

