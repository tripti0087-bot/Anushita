
import streamlit as st

st.title("College Admission Form")

name = st.text_input("Enter your name")
age = st.number_input("Enter your age", 15, 30)
course = st.selectbox("Select Course", ["BCA", "B.Tech", "BBA", "B.Com"])

if st.button("Submit"):
    st.success("Form Submitted Successfully!")
    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Course:", course)
