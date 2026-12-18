import streamlit as st

x = st.radio("Are you a student?", options=['yes', 'no'])

if x == 'yes':
    st.write("student")
else:
    st.write("Not student")

    st.text_input("Enter your name")
    st.number_input('hello')
