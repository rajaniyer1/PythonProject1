
import random
import streamlit as st
st.title("The Awesome Number Generator")
st.write("Click the button to generate a random number between 1 and 10.")
if st.button("Generate Number"):
    number = random.randint(1, 10)
    st.subheader(f"Your number is: {number}")
##ff