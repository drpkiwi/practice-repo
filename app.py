import random
import streamlit as st

st.title("Random Number Generator")

if st.button("Generate Number"):
    number = random.randint(1, 10)
    st.header(f"Your number is: {number}")