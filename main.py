import pickle
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Tip Predictor", layout="centered")

st.markdown("""
    <style>
    /* প্রিমিয়াম Ice Blue ব্যাকগ্রাউন্ড */
    .stApp {
        background: linear-gradient(155deg, #F4F9FD 0%, #E3F1FC 55%, #D2E8FA 100%);
        color: #162B44;
    }

    /* অ্যান্ড্রয়েড ফোনের মতো প্রিমিয়াম কার্ড */
    .block-container {
        max-width: 390px;
        margin: 1.5rem auto;
        padding: 1.6rem 1.3rem;
        background-color: #FFFFFF;
        border-radius: 22px;
        box-shadow: 0 14px 34px rgba(22, 43, 68, 0.12);
        border: 1px solid #C8E1F5;
    }

    h1, h2, h3, label, .stMarkdown p {
        color: #162B44 !important;
    }

    h1 {
        font-weight: 700 !important;
        letter-spacing: -0.4px;
    }

    /* প্রিমিয়াম ডিপ নেভি + গোল্ড অ্যাকসেন্ট বাটন */
    div.stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #1E3A5F 0%, #2B547E 100%);
        color: #FFFFFF !important;
        border: 1px solid #C59B27;
        border-radius: 12px;
        padding: 0.65rem 1rem;
        font-weight: 600;
        box-shadow: 0 4px 12px rgba(30, 58, 95, 0.22);
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #152943 0%, #1E3A5F 100%);
        border-color: #E0B843;
    }
    </style>
""", unsafe_allow_html=True)

st.title("Tip Predictor")

with open("model1.pkl", "rb") as f:
    model1 = pickle.load(f)

bill = st.number_input("Total bill", min_value=0.1, value=25.0)
sex = {"Female": 0, "Male": 1}[st.selectbox("Sex", ["Female", "Male"])]
smoker = {"No": 0, "Yes": 1}[st.selectbox("Smoker", ["No", "Yes"])]
day = {"Fri": 0, "Sat": 1, "Sun": 2, "Thur": 3}[st.selectbox("Day", ["Fri", "Sat", "Sun", "Thur"])]
time = {"Dinner": 0, "Lunch": 1}[st.selectbox("Time", ["Dinner", "Lunch"])]
size = st.number_input("Size (1-6)", min_value=1, max_value=6, value=2)

if st.button("Predict Tip"):
    df = pd.DataFrame([{
        "total_bill": float(bill),
        "sex": sex,
        "smoker": smoker,
        "day": day,
        "time": time,
        "size": int(size)
    }])
    st.success(f"Predict Tip: ${model1.predict(df)[0]:.2f}")