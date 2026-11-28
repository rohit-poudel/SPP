import streamlit as st
import joblib
import pandas as pd

model = joblib.load("ui_model.joblib")

st.title("Student performance predictor")
st.write("Predicts the final grade (G3) from the first two period grades and a few study habits.")

g1 = st.number_input("First period grade (G1, 0 to 20)", min_value=0, max_value=20, value=10, step=1)
g2 = st.number_input("Second period grade (G2, 0 to 20)", min_value=0, max_value=20, value=10, step=1)
studytime = st.number_input("Weekly study time (1: under 2 h, 2: 2 to 5 h, 3: 5 to 10 h, 4: over 10 h)", min_value=1, max_value=4, value=2, step=1)
absences = st.number_input("Number of school absences", min_value=0, max_value=75, value=4, step=1)
failures = st.number_input("Number of past class failures", min_value=0, max_value=3, value=0, step=1)
health = st.number_input("Current health (1: very bad, 5: very good)", min_value=1, max_value=5, value=3, step=1)

if st.button("Predict final grade"):
    row = pd.DataFrame(
        [[g1, g2, studytime, absences, failures, health]],
        columns=["G1", "G2", "studytime", "absences", "failures", "health"],
    )
    result = model.predict(row)[0]
    result = max(0, min(20, result))
    st.write("Predicted final grade (G3):", round(result, 1))
    st.caption("Estimate from a simple linear model trained on 316 students. It needs the first two period grades.")