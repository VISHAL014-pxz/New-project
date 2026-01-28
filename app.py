import streamlit as st

st.title("Hello World")
students=[
    {"name": "Alice", "age": 20},
    {"name": "Bob", "age": 22},
]
st.table(students)