
import streamlit as st
import runpy
import io
from contextlib import redirect_stdout
from pathlib import Path

st.set_page_config(
    page_title="Student Performance Management System",
    page_icon="🎓",
    layout="wide"
)

BASE_DIR = Path(__file__).parent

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
    st.info("Select a module from the sidebar.")

elif module == "Module 1 - NumPy and Pandas":
    st.subheader("Module 1 - NumPy and Pandas")

    output = io.StringIO()

    try:
        with redirect_stdout(output):
            runpy.run_path(str(BASE_DIR / "module1.py"))

        st.text("Dataset Analysis Results")
        st.code(output.getvalue())

    except Exception as e:
        st.error("Module 1 Error")
        st.exception(e)

elif module == "Module 2 - Data Visualization":
    st.subheader("Module 2 - Data Visualization")

    try:
        runpy.run_path(str(BASE_DIR / "module2.py"))

    except Exception as e:
        st.error("Module 2 Error")
        st.exception(e)

elif module == "Module 3 - Database and GUI":
    st.subheader("Module 3 - Database and GUI")

    try:
        runpy.run_path(str(BASE_DIR / "module3.py"))

    except Exception as e:
        st.error("Module 3 Error")
        st.exception(e)
