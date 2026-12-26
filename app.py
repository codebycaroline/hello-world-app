import streamlit as st
st.title("Hello, Stranger!✨")
st.write("Let's get to know you.")
name = st.text_input("What is your name?")
age = st.number_input("How old are you?", min_value=0, max_value=120, step=1)
if st.button("Get started"):
  if name.strip():
    st.success("Welcome," + name + "!")
    st.write("Your age is:", age)
    st.write("Next year you will turn:", age + 1)
    st.write("Have a wonderful day!")
  else: 
    st.warning("Please enter your name.")

st.divider()
st.caption("Designed and coded by Mumtoza")
