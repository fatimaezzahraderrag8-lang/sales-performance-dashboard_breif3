# 1️⃣ Import des librairies
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st
from sqlalchemy import create_engine

# 2️⃣ Connexion à PostgreSQL
engine = create_engine("postgresql+psycopg2://postgres:fatimaezzahra2004@localhost:5432/superstore_dbb")

# 3️⃣ Lecture des tables dans des DataFrames séparés
df_orders = pd.read_sql("SELECT * FROM orders", engine)
df_order_details = pd.read_sql("SELECT * FROM order_details", engine)
df_customers = pd.read_sql("SELECT * FROM customers", engine)
df_products = pd.read_sql("SELECT * FROM products", engine)
df_categories = pd.read_sql("SELECT * FROM categories", engine)
df_locations = pd.read_sql("SELECT * FROM locations", engine)
df_regions = pd.read_sql("SELECT * FROM regions", engine)

# 4️⃣ Fusion des tables pour avoir toutes les informations dans un seul DataFrame
df = df_orders.merge(df_order_details, on='order_id', how='left') \
              .merge(df_customers, on='customer_id', how='left') \
              .merge(df_products, on='product_id', how='left') \
              .merge(df_categories, on='category_id', how='left') \
              .merge(df_locations, on='location_id', how='left') \
              .merge(df_regions, on='region_id', how='left')

# 5️⃣ Préparation des données
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce') 
df['marge_margin'] = df['marge'] / df['sales']  

# 6️⃣ Calcul des KPIs
total_sales = df['sales'].sum()
total_marge = df['marge'].sum()
avg_marge_margin = df['marge_margin'].mean()

# 7️⃣ Streamlit Dashboard
st.title("Dashboard Commercial Superstore")

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_marge:,.0f}")
col3.metric("Avg Profit Margin", f"{avg_marge_margin:.2%}")

# Filtres interactifs
region = st.selectbox("Choisir une région", df['region'].dropna().unique())
category = st.selectbox("Choisir une catégorie", df['category'].dropna().unique())

filtered = df[(df['region'] == region) & (df['category'] == category)]
filtered = filtered.copy()

filtered['month_year'] = filtered['order_date'].dt.to_period('M')

# 8️⃣ Visualisations
# Ventes par mois
st.subheader("Ventes par mois")
monthly_sales = filtered.groupby('month_year')['sales'].sum()
monthly_sales.index = monthly_sales.index.to_timestamp()
st.line_chart(monthly_sales)

# Top 10 produits
st.subheader("Top 10 produits")
top_products = filtered.groupby('product_name')['sales'].sum().nlargest(10)
st.bar_chart(top_products)

# Heatmap Ventes vs Profit
st.subheader("Heatmap Ventes par Région et Catégorie")
pivot = filtered.pivot_table(values='sales', index='region', columns='category', aggfunc='sum')
fig, ax = plt.subplots(figsize=(10,5))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="Blues", ax=ax)
st.pyplot(fig)