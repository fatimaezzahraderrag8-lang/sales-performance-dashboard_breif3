import pandas as pd
from dashboard_conn import load_table

def prepare_data():

    df_orders = load_table("orders")

    df_orders.columns = df_orders.columns.str.lower().str.strip()
    print(df_orders.columns)

    # KPIs
    total_sales = df_orders["sales"].sum()
    total_profit = df_orders["marge"].sum()
    avg_margin = df_orders["profit_margin"].mean()

    return df_orders, total_sales, total_profit, avg_margin