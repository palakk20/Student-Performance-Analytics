import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(
    page_title="Student Performance Management System",
    layout="wide"
)

# Create database connection
conn = sqlite3.connect("student_performance.db")
cursor = conn.cursor()

st.title("Student Performance Management System")

# Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS student (
    Student_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Hours_Studied INTEGER,
    Attendance INTEGER,
    Parental_Involvement TEXT,
    Access_to_Resources TEXT,
    Extracurricular_Activities TEXT,
    Sleep_Hours INTEGER,
    Previous_Scores INTEGER,
    Motivation_Level TEXT,
    Internet_Access TEXT,
    Tutoring_Sessions INTEGER,
    Family_Income TEXT,
    Teacher_Quality TEXT,
    School_Type TEXT,
    Peer_Influence TEXT,
    Physical_Activity INTEGER,
    Learning_Disabilities TEXT,
    Parental_Education_Level TEXT,
    Distance_from_Home TEXT,
    Gender TEXT,
    Exam_Score INTEGER,
    Age INTEGER
)
""")
conn.commit()

# Add Age column if it does not exist
columns = [
    row[1] for row in cursor.execute(
        "PRAGMA table_info(student)"
    ).fetchall()
]

if "Age" not in columns:
    cursor.execute("ALTER TABLE student ADD COLUMN Age INTEGER")
    conn.commit()

st.success("SQLite Database and Student Table Created Successfully!")

# Import student records from CSV
st.subheader("Import Student Records from CSV")

uploaded_file = st.file_uploader(
    "Upload Student CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    if "Student_ID" in df.columns:
        df = df.drop(columns=["Student_ID"])

    required_columns = [
        'Hours_Studied', 'Attendance', 'Parental_Involvement',
        'Access_to_Resources', 'Extracurricular_Activities',
        'Sleep_Hours', 'Previous_Scores', 'Motivation_Level',
        'Internet_Access', 'Tutoring_Sessions', 'Family_Income',
        'Teacher_Quality', 'School_Type', 'Peer_Influence',
        'Physical_Activity', 'Learning_Disabilities',
        'Parental_Education_Level', 'Distance_from_Home',
        'Gender', 'Exam_Score'
    ]

    if all(col in df.columns for col in required_columns):

        if st.button("Insert CSV Records"):

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS import_log (
                File_Name TEXT PRIMARY KEY
            )
            """)

            cursor.execute(
                "SELECT File_Name FROM import_log WHERE File_Name = ?",
                (uploaded_file.name,)
            )

            if cursor.fetchone():
                st.warning("This CSV file has already been imported.")

            else:
                df = df[required_columns]

                query = """
                INSERT INTO student (
                    Hours_Studied, Attendance, Parental_Involvement,
                    Access_to_Resources, Extracurricular_Activities,
                    Sleep_Hours, Previous_Scores, Motivation_Level,
                    Internet_Access, Tutoring_Sessions, Family_Income,
                    Teacher_Quality, School_Type, Peer_Influence,
                    Physical_Activity, Learning_Disabilities,
                    Parental_Education_Level, Distance_from_Home,
                    Gender, Exam_Score
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """

                records = [
                    tuple(
                        None if pd.isna(value) else
                        (value.item() if hasattr(value, "item") else value)
                        for value in row
                    )
                    for row in df.itertuples(index=False, name=None)
                ]

                try:
                    cursor.executemany(query, records)

                    cursor.execute(
                        "INSERT INTO import_log VALUES (?)",
                        (uploaded_file.name,)
                    )

                    conn.commit()

                    st.success(
                        f"{len(records)} student records inserted successfully!"
                    )

                except sqlite3.Error as e:
                    conn.rollback()
                    st.error(f"Database Error: {e}")

    else:
        st.error("CSV file does not contain all required columns.")

# Add new student record
st.subheader("Add New Student")

with st.form("add_student"):

    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.number_input("Age", min_value=1, max_value=100, value=20)
    hours = st.number_input("Hours Studied", min_value=0, value=5)
    attendance = st.number_input(
        "Attendance", min_value=0, max_value=100, value=75
    )
    score = st.number_input(
        "Exam Score", min_value=0, max_value=100, value=70
    )

    add_button = st.form_submit_button("Add Student")

    if add_button:

        cursor.execute("""
        INSERT INTO student (
            Gender, Age, Hours_Studied, Attendance, Exam_Score
        )
        VALUES (?, ?, ?, ?, ?)
        """, (gender, age, hours, attendance, score))

        conn.commit()

        st.success(
            f"Student added successfully! Student ID: {cursor.lastrowid}"
        )

# Display all student records
st.subheader("View All Student Records")

records = pd.read_sql_query(
    "SELECT * FROM student",
    conn
)

st.dataframe(records, use_container_width=True)

# Update student record
st.subheader("Update Student Details")

with st.form("update_student"):

    update_id = st.number_input(
        "Enter Student ID to Update",
        min_value=1,
        step=1,
        key="update_id"
    )

    new_gender = st.selectbox(
        "Update Gender",
        ["Male", "Female"],
        key="update_gender"
    )

    new_age = st.number_input(
        "Update Age",
        min_value=1,
        max_value=100,
        value=20
    )

    new_hours = st.number_input(
        "Update Hours Studied",
        min_value=0,
        value=5
    )

    new_attendance = st.number_input(
        "Update Attendance",
        min_value=0,
        max_value=100,
        value=75
    )

    new_score = st.number_input(
        "Update Exam Score",
        min_value=0,
        max_value=100,
        value=70
    )

    update_button = st.form_submit_button("Update Student")

    if update_button:

        cursor.execute("""
        UPDATE student
        SET Gender = ?, Age = ?, Hours_Studied = ?,
            Attendance = ?, Exam_Score = ?
        WHERE Student_ID = ?
        """, (
            new_gender,
            new_age,
            new_hours,
            new_attendance,
            new_score,
            update_id
        ))

        conn.commit()

        if cursor.rowcount > 0:
            st.success("Student record updated successfully!")
        else:
            st.warning("Student ID not found.")

# Delete student record
st.subheader("Delete Student Record")

with st.form("delete_student"):

    delete_id = st.number_input(
        "Enter Student ID to Delete",
        min_value=1,
        step=1,
        key="delete_id"
    )

    delete_button = st.form_submit_button("Delete Student")

    if delete_button:

        cursor.execute(
            "DELETE FROM student WHERE Student_ID = ?",
            (delete_id,)
        )

        conn.commit()

        if cursor.rowcount > 0:
            st.success("Student record deleted successfully!")
        else:
            st.warning("Student ID not found.")

# Search student by ID
st.subheader("Search Student Details")

search_id = st.number_input(
    "Enter Student ID to Search",
    min_value=1,
    step=1,
    key="search_id"
)

if st.button("Search Student"):

    cursor.execute(
        "SELECT * FROM student WHERE Student_ID = ?",
        (search_id,)
    )

    student = cursor.fetchone()

    if student:

        columns = [
            description[0]
            for description in cursor.description
        ]

        result = pd.DataFrame([student], columns=columns)

        st.success("Student record found!")
        st.dataframe(result, use_container_width=True)

    else:
        st.warning("Student ID not found.")

# Close database connection
conn.close()