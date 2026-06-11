import streamlit as st
import pandas as pd
import plotly.express as px
from database import get_db_connection

st.set_page_config(page_title="Crypto Market Data Dashboard", layout="wide")
st.title("Real-Time Crypto Data Pipeline Dashboard")

def load_data():
    """Queries time-series data using optimized indexes."""
    query = """
    SELECT asset_id, price, market_cap, volume_24h, timestamp 
    FROM crypto_metrics 
    ORDER BY timestamp DESC 
    LIMIT 300;
    """
    conn = get_db_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df

df = load_data()

if df.empty:
    st.warning("Data pipeline is booting up... Please refresh in a few moments.")
else:
    # 1. Top Level Key Metrics Summary (Latest values)
    st.subheader("Current Asset Snapshot")
    cols = st.columns(3)
    unique_assets = ['bitcoin', 'ethereum', 'solana']
    
    for i, asset in enumerate(unique_assets):
        asset_df = df[df['asset_id'] == asset]
        if not asset_df.empty:
            latest = asset_df.iloc[0]
            with cols[i]:
                st.metric(
                    label=asset.upper(), 
                    value=f"${latest['price']:,}",
                    delta=f"Vol: ${latest['volume_24h']:,.0f}"
                )

    st.markdown("---")

    # 2. Interactive Time-Series Charts
    st.subheader("Historical Trajectory")
    asset_choice = st.selectbox("Select Crypto Asset to Analyze:", unique_assets)
    filtered_df = df[df['asset_id'] == asset_choice].sort_values('timestamp')

    if not filtered_df.empty:
        fig = px.line(
            filtered_df, 
            x='timestamp', 
            y='price', 
            title=f"{asset_choice.upper()} Live Micro-Trends",
            labels={'price': 'Price (USD)', 'timestamp': 'Time (UTC)'}
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Collecting baseline timeline parameters...")

    # 3. Raw Data Logs
    st.subheader("Ingested Data Audit Logs")
    st.dataframe(df, use_container_width=True)

    # Simple manual rerun system mimicking automated UI adjustments
    if st.button("Fetch Latest Logs"):
        st.rerun()
