import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Air Quality Dashboard")

# Load data
df = pd.read_csv("main_data.csv")

df["datetime"] = pd.to_datetime(df["datetime"])

st.sidebar.header("Filter")

# Filter Tahun
year = st.sidebar.selectbox("Pilih Tahun", sorted(df["year"].unique()))

# Filter Station
station = st.sidebar.selectbox("Pilih Station", df["station"].unique())

filtered_df = df[(df["year"] == year) & (df["station"] == station)]

st.subheader("Rata-rata PM2.5 per Bulan")

monthly = filtered_df.groupby("month")["PM2.5"].mean().reset_index()

fig, ax = plt.subplots()
ax.plot(monthly["month"], monthly["PM2.5"])
ax.set_xlabel("Bulan")
ax.set_ylabel("PM2.5")
ax.set_title(f"PM2.5 per Bulan ({station}, {year})")

st.pyplot(fig)

st.subheader("Ringkasan Statistik PM2.5")
st.write(filtered_df["PM2.5"].describe())
