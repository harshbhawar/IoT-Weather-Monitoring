import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(
    page_title="IoT Weather Monitoring",
    page_icon="🌤️",
    layout="wide"
)

# Load Dataset
df = pd.read_csv("weather_data.csv")

# Website Heading
st.title("🌤️ IoT Weather Monitoring System")
st.write("Temperature and Humidity Data Analysis Dashboard")

st.markdown("---")

# Calculate Statistics
avg_temp = df["Temperature"].mean()
max_temp = df["Temperature"].max()
min_temp = df["Temperature"].min()

avg_humidity = df["Humidity"].mean()
max_humidity = df["Humidity"].max()
min_humidity = df["Humidity"].min()

# Display Statistics
st.header("📊 Weather Statistics")

col1, col2, col3 = st.columns(3)

col1.metric("Average Temperature", f"{avg_temp:.2f} °C")
col2.metric("Maximum Temperature", f"{max_temp} °C")
col3.metric("Minimum Temperature", f"{min_temp} °C")

col4, col5, col6 = st.columns(3)

col4.metric("Average Humidity", f"{avg_humidity:.2f} %")
col5.metric("Maximum Humidity", f"{max_humidity} %")
col6.metric("Minimum Humidity", f"{min_humidity} %")

st.markdown("---")

# Temperature Graph
st.header("🌡️ Temperature Monitoring")

fig1, ax1 = plt.subplots(figsize=(10, 4))

ax1.plot(
    df["Reading"],
    df["Temperature"],
    marker="o"
)

ax1.set_xlabel("Reading Number")
ax1.set_ylabel("Temperature (°C)")
ax1.set_title("Temperature Analysis")
ax1.grid(True)

st.pyplot(fig1)

# Humidity Graph
st.header("💧 Humidity Monitoring")

fig2, ax2 = plt.subplots(figsize=(10, 4))

ax2.plot(
    df["Reading"],
    df["Humidity"],
    marker="o"
)

ax2.set_xlabel("Reading Number")
ax2.set_ylabel("Humidity (%)")
ax2.set_title("Humidity Analysis")
ax2.grid(True)

st.pyplot(fig2)

# Sensor Data Table
st.header("📋 Complete Sensor Readings")

st.dataframe(df, use_container_width=True)

# Footer
st.markdown("---")
st.caption("IoT-Based Weather Monitoring and Data Analysis Project")
st.caption("Note: This demonstration uses simulated sensor readings.")
