import utils.clients
import utils.http_session
import utils.transport
import utils.session
import streamlit as st
import pandas as pd

st.title("BMI Calculator")

height = st.slider("Enter Your Height (in cm): ", 100, 250, 175)
weight = st.slider("Enter Your weight (in kg): ", 10, 200, 70)

bmi = weight / ((height / 100) ** 2)

st.subheader(f"Your BMI is : {bmi:.2f}")

st.header("BMI Categories: ")
st.write("- Under Weight: BMI less than 18.5")
st.write("- Normal Weight: BMI between 18.5 and 24.9")
st.write("- OverWeight: BMI between 25 and 29.9")
st.write("- Obesity: BMI 30 or greater")
