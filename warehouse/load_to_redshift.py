import psycopg2
import os

HOST = os.getenv("REDSHIFT_HOST")
PORT = 5439
DBNAME = os.getenv("REDSHIFT_DB")
USER = os.getenv("REDSHIFT_USER")
PASSWORD = os.getenv("REDSHIFT_PASSWORD")

SQL = """
TRUNCATE TABLE stock_prices;

COPY stock_prices
FROM 's3://chris-stock-market-data-lake/raw/stock_data_2026-03-08.csv'
IAM_ROLE 'arn:aws:iam::380821404504:role/redshift-s3-access-role'
REGION 'us-east-2'
CSV
IGNOREHEADER 1;
"""

def load_data():
    conn = psycopg2.connect(
        host=HOST,
        port=PORT,
        dbname=DBNAME,
        user=USER,
        password=PASSWORD,
    )
    conn.autocommit = True

    cur = conn.cursor()
    print("Loading data into Redshift...")
    cur.execute(SQL)
    print("Data loaded successfully into Redshift.")

    cur.close()
    conn.close()


if __name__ == "__main__":
    load_data()