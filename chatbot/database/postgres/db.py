import os
import psycopg
from psycopg_pool import ConnectionPool
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@localhost:5432/{os.getenv('DB_NAME')}"

# ✅ Add open=False to avoid "pool opened at import time" warning
pool = ConnectionPool(
    conninfo=DATABASE_URL,
    max_size=10,
    open=False  # ✅ prevents warning: open pool explicitly when needed
)

def get_db_connection():
    if pool.closed:
        pool.open()  # ✅ open lazily
    return pool.connection()