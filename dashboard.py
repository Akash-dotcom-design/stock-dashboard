import streamlit as st
import pandas as pd
import plotly.express as px

# Load the cleaned data
df = pd.read_csv("cleaned_stocks.csv")
df['Date'] = pd.to_datetime(df['Date'])

# Page title
st.title("📈 S&P 500 Stock Market Dashboard")

# Sidebar filter — pick a stock
st.sidebar.header("🔍 Pick a Stock")
symbols = sorted(df['Symbol'].unique().tolist())
selected_symbol = st.sidebar.selectbox("Select Stock Symbol", symbols)

# Filter data for selected stock
filtered_df = df[df['Symbol'] == selected_symbol]

# Show KPI numbers at the top
st.subheader(f"📌 Key Stats for {selected_symbol}")
col1, col2, col3 = st.columns(3)
col1.metric("Latest Price", f"${filtered_df['Close'].iloc[-1]:.2f}")
col2.metric("Highest Ever", f"${filtered_df['High'].max():.2f}")
col3.metric("Lowest Ever", f"${filtered_df['Low'].min():.2f}")

st.divider()

# Line chart — price over time
st.subheader("📉 Price Over Time")
fig = px.line(filtered_df, x='Date', y='Close')
st.plotly_chart(fig, use_container_width=True)