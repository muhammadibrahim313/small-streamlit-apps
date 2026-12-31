import streamlit as st


def calculate_bmi(weight, height):
    """Weight in kg, height in cm."""
    return weight / (height / 100) ** 2


def interpret_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal weight"
    if bmi < 30:
        return "Overweight"
    return "Obese"


st.set_page_config(page_title="BMI Calculator", page_icon="⚖️")
st.title("BMI Calculator")
st.write("Enter your weight and height to get your Body Mass Index.")

left, right = st.columns(2)
weight = left.number_input("Weight in kg", min_value=1.0, max_value=400.0, value=70.0, step=0.5)
height = right.number_input("Height in cm", min_value=50.0, max_value=260.0, value=170.0, step=0.5)

bmi = calculate_bmi(weight, height)
result = interpret_bmi(bmi)
st.metric("Your BMI", f"{bmi:.1f}")
st.write(f"**{result}**")
st.caption("The groups are for adults. BMI does not see muscle, age or body type, so it is only a first hint.")

st.download_button("Download the result", f"Weight: {weight} kg\nHeight: {height} cm\nBMI: {bmi:.1f} ({result})\n", file_name="bmi.txt")
st.sidebar.caption("Made by [Muhammad Ibrahim Qasmi](https://ibrahimqasmi.com)")
