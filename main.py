import streamlit as st
from title import render_title

st.set_page_config(page_title="Simple Calculator", page_icon="🧮", layout="centered")

render_title()

st.markdown("### Calculator")
with st.container(border=True):
    with st.form("calculator"):
        left, right = st.columns(2)
        num1 = left.number_input("First number", value=0.0)
        num2 = right.number_input("Second number", value=0.0)
        operation = st.selectbox(
            "Operation",
            ["Addition", "Subtraction", "Multiplication", "Division"],
        )
        calculate = st.form_submit_button("Calculate", use_container_width=True)

    if calculate:
        if operation == "Addition":
            result = num1 + num2
        elif operation == "Subtraction":
            result = num1 - num2
        elif operation == "Multiplication":
            result = num1 * num2
        elif num2 != 0:
            result = num1 / num2
        else:
            result = None
            st.error("Cannot divide by zero.")

        if result is not None:
            st.success(f"Result: {result:g}")
