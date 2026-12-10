
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load the provided CSV dataset
BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "StudentPerformanceFactors - StudentPerformanceFactors.csv"

df = pd.read_csv(CSV_FILE)

# Handle missing values
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].fillna(df[col].mode().iloc[0])

# Create performance category
df['Performance_Category'] = df['Exam_Score'].apply(
    lambda x: 'Excellent' if x >= 80 else
    'Good' if x >= 60 else 'Needs Improvement'
)

# Dashboard title
st.title("Student Performance Analytics Dashboard")

# Overall student statistics
st.subheader("Overall Student Statistics")

col1, col2, col3 = st.columns(3)

col1.metric("Average Exam Score", round(df['Exam_Score'].mean(), 2))
col2.metric("Average Attendance", round(df['Attendance'].mean(), 2))
col3.metric("Average Study Hours", round(df['Hours_Studied'].mean(), 2))

# Interactive filters
st.sidebar.header("Student Filters")

gender_options = sorted(df['Gender'].unique().tolist())
parent_options = sorted(df['Parental_Involvement'].unique().tolist())
resource_options = sorted(df['Access_to_Resources'].unique().tolist())
motivation_options = sorted(df['Motivation_Level'].unique().tolist())

gender = st.sidebar.multiselect(
    "Gender",
    gender_options,
    default=gender_options
)

parent = st.sidebar.multiselect(
    "Parental Involvement",
    parent_options,
    default=parent_options
)

resources = st.sidebar.multiselect(
    "Access to Resources",
    resource_options,
    default=resource_options
)

motivation = st.sidebar.multiselect(
    "Motivation Level",
    motivation_options,
    default=motivation_options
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

    # Bar Chart
    st.subheader("Average Exam Score by Gender")

    fig, ax = plt.subplots()

    filtered_df.groupby('Gender')['Exam_Score'].mean().plot(
        kind='bar', ax=ax
    )

    ax.set_xlabel("Gender")
    ax.set_ylabel("Average Exam Score")
    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    # Pie Chart
    st.subheader("Performance Category Distribution")

    fig, ax = plt.subplots()

    filtered_df['Performance_Category'].value_counts().plot(
        kind='pie',
        autopct='%1.1f%%',
        ax=ax
    )

    ax.set_ylabel("")
    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    # Histogram
    st.subheader("Exam Score Distribution")

    fig, ax = plt.subplots()

    ax.hist(
        filtered_df['Exam_Score'],
        bins=10,
        edgecolor='black'
    )

    ax.set_xlabel("Exam Score")
    ax.set_ylabel("Number of Students")
    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    # Scatter Plot
    st.subheader("Study Hours vs Exam Score")

    fig, ax = plt.subplots()

    ax.scatter(
        filtered_df['Hours_Studied'],
        filtered_df['Exam_Score']
    )

    ax.set_xlabel("Hours Studied")
    ax.set_ylabel("Exam Score")
    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    # Comparative Summary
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
