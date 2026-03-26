import pandas as pd
from sqlalchemy import create_engine

def get_connection():
    # connexion PostgreSQL
    engine = create_engine("postgresql+psycopg2://postgres:fatimaezzahra2004@localhost:5432/superstore_dbb")
    return engine.connect()

def load_table(table_name):
    conn = get_connection()
    df = pd.read_sql(f"SELECT * FROM {table_name}", conn)
    conn.close()
    return df