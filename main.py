import streamlit as st

# Streamlit page configuration
st.set_page_config(page_title="Calci - Simple Calculator", page_icon="🧮", layout="centered")

# Title
st.title("🧮 Calci - Simple Calculator")

# Input fields for numbers
num1 = st.number_input("Enter first number", format="%.2f")
num2 = st.number_input("Enter second number", format="%.2f")

# Operation selection
operation = st.selectbox("Select Operation", ["Add", "Subtract", "Multiply", "Divide"])

# Perform calculation
def calculate(n1, n2, op):
    if op == "Add":
        return n1 + n2
    elif op == "Subtract":
        return n1 - n2
    elif op == "Multiply":
        return n1 * n2
    elif op == "Divide":
        if n2 == 0:
            return "Error: Division by zero"
        return n1 / n2

# Button to calculate
if st.button("Calculate"):
    result = calculate(num1, num2, operation)
    st.subheader("Result:")
    st.success(result)
