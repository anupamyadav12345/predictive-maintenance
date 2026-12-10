
import os
from pathlib import Path

import requests
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from dotenv import load_dotenv

# Load environment variables from project root
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_URL = os.getenv("API_URL")

if not API_URL:
    st.error("API_URL is not configured in the .env file.")
    st.stop()

# Dashboard configuration
st.set_page_config(
    page_title="Predictive Maintenance Dashboard",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Predictive Maintenance Dashboard")
st.caption("Live machine monitoring and failure prediction")

# Store readings between refreshes
if "history" not in st.session_state:
    st.session_state.history = []

# Fetch latest sensor data
if st.button("Refresh Sensor Data"):
    try:
        response = requests.get(f"{API_URL}/sensor", timeout=5)
        response.raise_for_status()

        data = response.json()
        st.session_state.history.append(data)

    except requests.RequestException as error:
        st.error(f"Could not connect to API: {error}")

# Display latest reading
if st.session_state.history:
    latest = st.session_state.history[-1]

    probability = latest["failure_probability"]
    status = latest["status"]

    st.subheader("Machine Status")

    col1, col2, col3 = st.columns(3)

    col1.metric("Failure Probability", f"{probability:.2%}")
    col2.metric("Machine Status", status)
    col3.metric("Alert", "YES" if latest["alert"] else "NO")

    if latest["alert"]:
        st.error("⚠️ High failure risk! Maintenance is recommended.")
    else:
        st.success("Machine operating normally.")

    st.subheader("Live Sensor Readings")

    readings = latest["sensor_readings"]

    col1, col2, col3 = st.columns(3)

    col1.metric("Air Temperature", f"{readings['Air temperature [K]']:.2f} K")
    col2.metric("Process Temperature", f"{readings['Process temperature [K]']:.2f} K")
    col3.metric("Rotational Speed", f"{readings['Rotational speed [rpm]']:.2f} rpm")

    col4, col5 = st.columns(2)

    col4.metric("Torque", f"{readings['Torque [Nm]']:.2f} Nm")
    col5.metric("Tool Wear", f"{readings['Tool wear [min]']:.2f} min")

    st.caption(f"Last updated: {latest['timestamp']}")

    # Probability history chart
    st.subheader("Failure Probability History")

    history_df = pd.DataFrame([
        {
            "Reading": index + 1,
            "Failure Probability": item["failure_probability"]
        }
        for index, item in enumerate(st.session_state.history)
    ])

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=history_df["Reading"],
        y=history_df["Failure Probability"],
        mode="lines+markers",
        name="Failure Probability"
    ))

    fig.add_hline(
        y=0.7,
        line_dash="dash",
        annotation_text="Alert Threshold (70%)"
    )

    fig.update_layout(
        xaxis_title="Sensor Reading",
        yaxis_title="Failure Probability",
        yaxis=dict(range=[0, 1]),
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Click 'Refresh Sensor Data' to get your first sensor reading.")
