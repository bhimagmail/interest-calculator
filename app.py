import streamlit as st

st.title("Interest Calculator")

principal = st.number_input("Principal Amount", value=1000.0)
rate = st.number_input("Interest Rate (%)", value=5.0)
time = st.number_input("Time (Years)", value=1.0)

interest = (principal * rate * time) / 100
total = principal + interest

st.success(f"Interest = ${interest:.2f}")
st.info(f"Total Amount = ${total:.2f}")