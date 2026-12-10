import streamlit as st

st.set_page_config(
    page_title="Student Performance Management System",
    page_icon="🎓",
    layout="wide"
)

st.title("Student Performance Analytics and Management System")

st.sidebar.title("Navigation")

module = st.sidebar.radio(
    "Select Module",
    [
        "Home",
        "Module 1 - NumPy and Pandas",
        "Module 2 - Data Visualization",
        "Module 3 - Database and GUI"
    ]
)

if module == "Home":
    st.subheader("Welcome!")
    st.write("Student Performance Analytics and Management System")
    st.write("Select a module from the sidebar.")

elif module == "Module 1 - NumPy and Pandas":
    st.subheader("Module 1 - NumPy and Pandas")
    st.write("Dataset analysis and statistical operations.")

elif module == "Module 2 - Data Visualization":
    st.subheader("Module 2 - Data Visualization")
    st.write("Student Performance Dashboard.")

elif module == "Module 3 - Database and GUI":
    st.subheader("Module 3 - Database and GUI")
    st.write("Student Performance Management System.")