import streamlit as st

# Text input
movie = st.text_input("Favorite Movie?")
st.write(f"Your favorite movie is: {movie}")

# Button
if st.button("Click Me"):
    st.write("Button was clicked!")

# Slider
age = st.slider("Select your age", 0, 100, 25)
st.write(f"Your age is: {age}")