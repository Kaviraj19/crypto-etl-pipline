# Crypto ETL Pipeline

<img width="1920" height="950" alt="image" src="https://github.com/user-attachments/assets/bcdc3ca1-fc52-4e83-b318-5c94367b7785" /><img width="1797" height="492" alt="image" src="https://github.com/user-attachments/assets/8f67ffdb-2fca-44ac-8f0a-6ec00b12d1e5" />


A continuous background ETL pipeline, a real-time Streamlit dashboard frontend, and full multi-container Docker orchestration. This architecture keeps the heavy data-fetching logic entirely separate from the web dashboard server.

## Architecture
* **ETL Pipeline**: An automated background Python script that pulls live pricing data from CoinGecko, transforms it, and loads it into the database every 60 seconds.
* **Database**: PostgreSQL database handling structured metric storage with optimized indexing for time-series data.
* **Dashboard**: A real-time web application built with Streamlit and Plotly to monitor metrics and trend history.
* **Orchestration**: Fully containerized environment using Docker Compose.

## Prerequisites
* Docker
* Docker Compose

## Quickstart

1. Clone this repository or copy the directory structure.
2. Open a terminal in the root directory (`crypto-etl-pipeline`).
3. Run the following command to build and spin up the environment:
   ```bash
   docker-compose up --build
   ```
4. Access the dashboard:
   Navigate to [http://localhost:8501](http://localhost:8501) in your browser.

## Tech Stack
* Python 3.11
* PostgreSQL 15
* Streamlit
* Plotly
* Requests
* Pandas
