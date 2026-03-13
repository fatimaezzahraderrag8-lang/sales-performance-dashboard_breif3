# 1️⃣ Import des librairies
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st
from sqlalchemy import create_engine

# 2️⃣ Connexion à PostgreSQL
engine = create_engine("postgresql+psycopg2://postgres:fatimaezzahra2004@localhost:5432/superstore_dbb")
# Exemple : lecture de la table ventes
df = pd.read_sql("SELECT * FROM orders", engine)

# 3️⃣ Préparation des données
df['order_date'] = pd.to_datetime(df['order_date'])
df['month_year'] = df['order_date'].dt.to_period('M')
#df['profit_margin'] = df['profit'] / df['sales']

# 4️⃣ Calcul des KPIs
total_sales = df['sales'].sum()
total_profit = df['profit'].sum()
avg_profit_margin = df['profit_ratio'].mean()

# 5️⃣ Streamlit Dashboard
st.title("📊 Dashboard Commercial")

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"{total_sales:,.0f}")
col2.metric("Total Profit", f"{total_profit:,.0f}")
col3.metric("Avg Profit Margin", f"{avg_profit_margin:.2%}")

# Filtres interactifs
region = st.selectbox("Choisir une région", df['region'].unique())
category = st.selectbox("Choisir une catégorie", df['category'].unique())

filtered = df[(df['region'] == region) & (df['category'] == category)]

# 6️⃣ Visualisations
st.subheader("Ventes par mois")
monthly_sales = filtered.groupby('month_year')['sales'].sum()
st.line_chart(monthly_sales)

st.subheader("Top 10 produits")
top_products = filtered.groupby('product_name')['sales'].sum().nlargest(10)
st.bar_chart(top_products)

st.subheader("Heatmap Ventes vs Profit")
pivot = filtered.pivot_table(values='sales', index='region', columns='category', aggfunc='sum')
fig, ax = plt.subplots()
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="Blues", ax=ax)
st.pyplot(fig)
