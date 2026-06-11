import os
import time
import psycopg2
from psycopg2.extras import execute_values

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "crypto_db")
DB_USER = os.getenv("DB_USER", "crypto_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "crypto_password")

def get_db_connection():
    """Retries connection to handle cases where Postgres container isn't ready yet."""
    for i in range(5):
        try:
            conn = psycopg2.connect(
                host=DB_HOST,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASSWORD
            )
            return conn
        except psycopg2.OperationalError:
            time.sleep(3)
    raise Exception("Could not connect to the database after 5 attempts.")

def init_db():
    """Initializes table schema and creates optimization indexes."""
    query = """
    CREATE TABLE IF NOT EXISTS crypto_metrics (
        id SERIAL PRIMARY KEY,
        asset_id VARCHAR(50) NOT NULL,
        price NUMERIC(18, 4) NOT NULL,
        market_cap NUMERIC(18, 2),
        volume_24h NUMERIC(18, 2),
        timestamp TIMESTAMPTZ NOT NULL
    );
    CREATE INDEX IF NOT EXISTS idx_asset_timestamp 
    ON crypto_metrics (asset_id, timestamp DESC);
    """
    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute(query)
    conn.commit()
    conn.close()
