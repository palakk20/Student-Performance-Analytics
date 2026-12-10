import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Student Performance Dashboard", layout="wide")

df = pd.read_excel("StudentPerformanceFactors.xlsx")

# Create performance category
df['Performance_Category'] = df['Exam_Score'].apply(
    lambda x: 'Excellent' if x >= 80 else
    'Good' if x >= 60 else 'Needs Improvement'
)

# Display dashboard title
st.title("Student Performance Analytics Dashboard")

# Display overall statistics
col1, col2, col3 = st.columns(3)

col1.metric("Average Exam Score", round(df['Exam_Score'].mean(), 2))
col2.metric("Average Attendance", round(df['Attendance'].mean(), 2))
col3.metric("Average Study Hours", round(df['Hours_Studied'].mean(), 2))

# Create interactive filters
st.sidebar.header("Student Filters")

gender = st.sidebar.multiselect(
    "Gender",
    df['Gender'].dropna().unique(),
    default=df['Gender'].dropna().unique()
)

parent = st.sidebar.multiselect(
    "Parental Involvement",
    df['Parental_Involvement'].dropna().unique(),
    default=df['Parental_Involvement'].dropna().unique()
)

resources = st.sidebar.multiselect(
    "Access to Resources",
    df['Access_to_Resources'].dropna().unique(),
    default=df['Access_to_Resources'].dropna().unique()
)

motivation = st.sidebar.multiselect(
    "Motivation Level",
    df['Motivation_Level'].dropna().unique(),
    default=df['Motivation_Level'].dropna().unique()
)

# Filter student records
filtered_df = df[
    (df['Gender'].isin(gender)) &
    (df['Parental_Involvement'].isin(parent)) &
    (df['Access_to_Resources'].isin(resources)) &
    (df['Motivation_Level'].isin(motivation))
]

# Display filtered records
st.subheader("Filtered Student Records")
st.write("Total Students:", len(filtered_df))
st.dataframe(filtered_df, use_container_width=True)

if not filtered_df.empty:

    # Display average exam score by gender
    st.subheader("Average Exam Score by Gender")

    fig, ax = plt.subplots()

    filtered_df.groupby('Gender')['Exam_Score'].mean().plot(
        kind='bar', ax=ax
    )

    ax.set_xlabel("Gender")
    ax.set_ylabel("Average Exam Score")
    st.pyplot(fig)
    plt.close(fig)

    # Display performance category distribution
    st.subheader("Performance Category Distribution")

    fig, ax = plt.subplots()

    filtered_df['Performance_Category'].value_counts().plot(
        kind='pie', autopct='%1.1f%%', ax=ax
    )

    ax.set_ylabel("")
    st.pyplot(fig)
    plt.close(fig)

    # Display exam score distribution
    st.subheader("Exam Score Distribution")

    fig, ax = plt.subplots()

    ax.hist(filtered_df['Exam_Score'], bins=10, edgecolor='black')
    ax.set_xlabel("Exam Score")
    ax.set_ylabel("Number of Students")

    st.pyplot(fig)
    plt.close(fig)

    # Display study hours and exam score relationship
    st.subheader("Study Hours vs Exam Score")

    fig, ax = plt.subplots()

    ax.scatter(
        filtered_df['Hours_Studied'],
        filtered_df['Exam_Score']
    )

    ax.set_xlabel("Hours Studied")
    ax.set_ylabel("Exam Score")

    st.pyplot(fig)
    plt.close(fig)

    # Display comparative summary table
    st.subheader("Average Exam Score by Parental Involvement")

    summary = filtered_df.groupby(
        'Parental_Involvement'
    )['Exam_Score'].mean().reset_index()

    summary.columns = [
        'Parental Involvement',
        'Average Exam Score'
    ]

    st.dataframe(summary, use_container_width=True)

else:
    st.warning("No student records found. Please change the filters.")

# Download filtered records
st.subheader("Download Student Records")

csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="filtered_student_records.csv",
    mime="text/csv"
)