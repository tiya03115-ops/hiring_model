# NOTE:
# This app requires Streamlit environment.
# Run using: streamlit run app.py

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# -------- MODEL --------
def logistic_growth(t, P0, K, r):
    return K / (1 + ((K - P0) / P0) * np.exp(-r * t))

# -------- PAGE CONFIG --------
st.set_page_config(page_title="Hiring Dashboard", layout="wide")

# -------- CUSTOM UI (RESTORED + IMPROVED) --------
st.markdown("""
    <style>
    .stApp {
        background-color: #1E1F3A;
    }

    .main > div {
        background-color: #25274D;
        border: 3px solid #6C63FF;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.4), 0 0 20px rgba(157, 78, 221, 0.4);
        padding: 25px;
    }

    .header-box {
        background: linear-gradient(90deg, #5F4BFF, #A259FF, #C77DFF);
        padding: 15px;
        border-radius: 12px;
        text-align: center;
        color: white;
        font-size: 32px;
        font-weight: bold;
        margin-bottom: 20px;
        box-shadow: 0 0 15px rgba(199, 125, 255, 0.6);
    }

    .section {
        font-size: 18px;
        font-weight: bold;
        color: #C77DFF;
        margin-bottom: 10px;
    }

    .stButton>button {
        background: linear-gradient(90deg, #7B2CBF, #9D4EDD);
        color: white;
        border-radius: 10px;
        box-shadow: 0 0 10px rgba(157, 78, 221, 0.6);
    }

    .stButton>button:hover {
        box-shadow: 0 0 18px rgba(199, 125, 255, 0.9);
        transform: scale(1.03);
    }
    </style>
""", unsafe_allow_html=True)

# -------- HEADER --------
st.markdown('<div class="header-box">📊 Corporate Hiring Dashboard</div>', unsafe_allow_html=True)

# -------- LAYOUT --------
col1, col2 = st.columns([1, 1.5])

# -------- INPUT PANEL --------
with col1:
    st.markdown('<div class="section">🧾 Input Parameters</div>', unsafe_allow_html=True)

    P0 = st.number_input("Initial Employees", value=50)
    K = st.number_input("Max Workforce", value=500)
    r = st.number_input("Growth Rate", value=0.3)
    time_period = st.number_input("Time (Months)", value=24)

    simulate = st.button("Simulate")

# -------- OUTPUT PANEL --------
with col2:
    st.markdown('<div class="section">📈 Results</div>', unsafe_allow_html=True)

    if simulate:
        t = np.linspace(0, time_period, 50)
        employees = logistic_growth(t, P0, K, r)

        df = pd.DataFrame({
            "Time (Months)": np.round(t, 2),
            "Employees": employees.astype(int)
        })

        # -------- SELECT COLUMN --------
        selected_column = st.selectbox("Select data to visualize", df.columns)

        # -------- GRAPH --------
        fig, ax = plt.subplots(figsize=(5,3))
        ax.plot(df["Time (Months)"], df[selected_column], color="#C77DFF", linewidth=2)

        # Grid added
        ax.grid(True, linestyle='--', alpha=0.5)

        ax.set_xlabel("Time (Months)", color='white')
        ax.set_ylabel(selected_column, color='white')
        ax.set_title(f"{selected_column} vs Time", color='white')

        ax.tick_params(colors='white')
        fig.patch.set_facecolor('#25274D')
        ax.set_facecolor('#25274D')

        st.pyplot(fig, use_container_width=True)

        # -------- TABLE --------
        st.markdown('<div class="section">📋 Data Table</div>', unsafe_allow_html=True)

        st.dataframe(df, use_container_width=True, height=350)
