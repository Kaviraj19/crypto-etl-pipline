import time
import requests
from datetime import datetime, timezone
from database import init_db, get_db_connection

COINS = "bitcoin,ethereum,solana"

def fetch_crypto_data():
    """Extracts raw JSON payloads from the CoinGecko REST API."""
    url = f"https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": COINS,
        "vs_currencies": "usd",
        "include_market_cap": "true",
        "include_24hr_vol": "true"
    }
    
    response = requests.get(url, params=params)
    
    # Handle rate limits (HTTP 429) gracefully
    if response.status_code == 429:
        print("Rate limit reached. Backing off for 60 seconds...")
        time.sleep(60)
        return None
        
    response.raise_for_status()
    return response.json()

def transform_and_load(raw_data):
    """Transforms nested, unstructured JSON data and structures it into PostgreSQL."""
    if not raw_data:
        return

    current_time = datetime.now(timezone.utc)
    conn = get_db_connection()
    
    try:
        with conn.cursor() as cur:
            for asset_id, metrics in raw_data.items():
                # Extract, flatten, and enforce strong data type-casting rules
                price = float(metrics.get("usd", 0.0))
                market_cap = float(metrics.get("usd_market_cap", 0.0))
                volume_24h = float(metrics.get("usd_24h_vol", 0.0))
                
                cur.execute(
                    """
                    INSERT INTO crypto_metrics (asset_id, price, market_cap, volume_24h, timestamp)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (asset_id, price, market_cap, volume_24h, current_time)
                )
        conn.commit()
        print(f"[{current_time}] Successfully ingested live metrics.")
    except Exception as e:
        print(f"Error executing data load: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    print("Starting Automated Data Pipeline...")
    init_db()
    
    # Infinite high-frequency automation loop (runs every 60 seconds)
    while True:
        try:
            data = fetch_crypto_data()
            transform_and_load(data)
        except Exception as e:
            print(f"Pipeline error: {e}")
        time.sleep(60)
