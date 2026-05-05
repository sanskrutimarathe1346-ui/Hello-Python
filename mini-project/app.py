import streamlit as st
import joblib
from rules import rule_based_decision

# Load ML model
model = joblib.load("model.pkl")
le_trend = joblib.load("trend_encoder.pkl")
le_decision = joblib.load("decision_encoder.pkl")

st.title("📈 Stock Market Expert System")

st.write("Hybrid System: Rule-Based + Machine Learning")

# Inputs
price = st.number_input("Enter Stock Price", value=100.0)
volume = st.number_input("Enter Volume", value=2000)

trend = st.selectbox("Select Market Trend", ["up", "down", "stable"])
volume_type = st.selectbox("Volume Type", ["high", "low"])

if st.button("Predict"):

    # Rule-based output
    rule_output = rule_based_decision(trend, volume_type)

    # ML prediction
    trend_encoded = le_trend.transform([trend])[0]
    ml_pred = model.predict([[price, volume, trend_encoded]])
    ml_output = le_decision.inverse_transform(ml_pred)[0]

    st.subheader("📊 Results")
    st.write("Rule-Based Decision:", rule_output)
    st.write("ML-Based Decision:", ml_output)

    if rule_output == ml_output:
        st.success(f"Final Decision: {ml_output}")
    else:
        st.warning(f"Conflict detected → Prefer ML Decision: {ml_output}")
