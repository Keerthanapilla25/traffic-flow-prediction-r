import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Traffic Flow Prediction",
    page_icon="✨",
    layout="centered"
)

# ---------------- BISQUE BACKGROUND & STYLING ----------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: bisque;  /* bisque background */
        color: #000000;            /* black text */
    }
    .big-title {
        font-size: 44px;
        font-weight: bold;
        color: #000000;
        text-align: center;
        text-shadow: 1px 1px 3px #fff;
        margin-bottom: 5px;
    }
    .sub-text {
        text-align: center;
        font-size: 18px;
        color: #000000;
        margin-bottom: 25px;
        text-shadow: 1px 1px 2px #fff;
    }
    .card {
        background-color: rgba(255, 255, 255, 0.8); /* slightly transparent white card */
        padding: 25px;
        border-radius: 18px;
        box-shadow: 0px 8px 25px rgba(0,0,0,0.3);
        margin-bottom: 20px;
    }
    .stButton>button {
        background: linear-gradient(90deg, #cc6600, #ff9933);
        color: white;
        border-radius: 12px;
        height: 3em;
        font-size: 18px;
        font-weight: bold;
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #ff9933, #cc6600);
    }
    .stAlert {
        border-radius: 12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- HEADER ----------------
st.markdown('<div class="big-title">🚦 Traffic Flow Prediction</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-text">Predict traffic volume using Machine Learning</div>', unsafe_allow_html=True)

# ---------------- LOAD MODEL & SCALER ----------------
@st.cache_resource
def load_model():
    try:
        # Get the directory where app.py is located
        script_dir = os.path.dirname(os.path.abspath(__file__))
        
        model_path = os.path.join(script_dir, "traffic_model.pkl")
        scaler_path = os.path.join(script_dir, "scaler.pkl")
        
        with open(model_path, "rb") as f:
            model = pickle.load(f)
        with open(scaler_path, "rb") as f:
            scaler = pickle.load(f)
        return model, scaler
    except FileNotFoundError as e:
        st.error(f"❌ Error: Could not find model files. {str(e)}")
        st.stop()
    except Exception as e:
        st.error(f"❌ Error loading model: {str(e)}")
        st.stop()

model, scaler = load_model()

# ---------------- INPUT SECTION ----------------
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("## 🚦 Enter Traffic Parameters")

col1, col2 = st.columns(2)

# Time and Days
Time = [f"{h}:00" for h in range(24)]
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

with col1:
    hour_label = st.selectbox("Day of time", Time, index=8)
    hour = int(hour_label.split(":")[0])

with col2:
    day_label = st.selectbox("Day of Week", days, index=0)
    day = days.index(day_label)

# Automatic Peak Hour
peak_hours_list = [8, 9, 18, 19]
peak_hour = 1 if hour in peak_hours_list else 0
st.markdown(f"**Automatically detected Peak Hour:** {'Yes' if peak_hour==1 else 'No'}")

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- PREDICTION ----------------
if st.button("🚦 Predict Traffic Flow", use_container_width=True):
    input_data = np.array([[hour, day, peak_hour]])
    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)[0]

    st.balloons()

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("## Prediction Result")
    st.success(f"Predicted Traffic Volume: **{int(prediction)} vehicles**")

    # Traffic Levels
    if prediction >= 200:
        st.markdown("### ⚠️ High Traffic")
    elif prediction >= 100:
        st.markdown("### 🙂 Moderate Traffic")
    else:
        st.markdown("### ✅ Low Traffic")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("✨ Built with streamlit & Machine Learning | Traffic Flow Prediction 🚦")  