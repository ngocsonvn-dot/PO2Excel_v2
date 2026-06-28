import sqlite3
from core.logger import get_logger

logger = get_logger("DB")

DB_PATH = "data/app.db"

def get_connection():
    logger.info("Connecting SQLite...")
    return sqlite3.connect(DB_PATH)