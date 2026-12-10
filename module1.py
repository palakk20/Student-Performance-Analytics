
import pandas as pd
import numpy as np
from pathlib import Path

# Load dataset
BASE_DIR = Path(__file__).parent
EXCEL_FILE = BASE_DIR / "StudentPerformanceFactors.xlsx"

df = pd.read_excel(EXCEL_FILE)

# Display first 10 records
print("First 10 Records:")
print(df.head(10))

# Display dataset information
print("\nDataset Information:")
df.info()

# Identify and handle missing values
print("\nMissing Values:")
print(df.isnull().sum())

df['Teacher_Quality'] = df['Teacher_Quality'].fillna(
    df['Teacher_Quality'].mode()[0]
)

df['Parental_Education_Level'] = df['Parental_Education_Level'].fillna(
    df['Parental_Education_Level'].mode()[0]
)

df['Distance_from_Home'] = df['Distance_from_Home'].fillna(
    df['Distance_from_Home'].mode()[0]
)

print("\nMissing Values After Handling:")
print(df.isnull().sum())

# Calculate statistical values
scores = df['Exam_Score']

print("\nMean:", np.mean(scores))
print("Median:", np.median(scores))
print("Standard Deviation:", np.std(scores))

# Find minimum and maximum study hours
print("\nMinimum Hours Studied:", df['Hours_Studied'].min())
print("Maximum Hours Studied:", df['Hours_Studied'].max())

# Count students scoring above 80
count = (df['Exam_Score'] > 80).sum()
print("\nStudents scoring above 80:", count)

# Calculate student efficiency
df['Student_Efficiency'] = df['Exam_Score'] / df['Hours_Studied']

print("\nStudent Efficiency:")
print(
    df[['Exam_Score', 'Hours_Studied', 'Student_Efficiency']].head(10)
)

# Create performance category
df['Performance_Category'] = np.where(
    df['Exam_Score'] >= 80, 'Excellent',
    np.where(df['Exam_Score'] >= 60, 'Good', 'Needs Improvement')
)

print("\nPerformance Category:")
print(df[['Exam_Score', 'Performance_Category']].head(10))
