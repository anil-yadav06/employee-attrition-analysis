import pandas as pd
import os
import mysql.connector

# Read credentials from the environment rather than storing them in the script.
mysql_user = os.environ.get("MYSQL_USER")
mysql_password = os.environ.get("MYSQL_PASSWORD")
if not mysql_user or not mysql_password:
    raise SystemExit("Set MYSQL_USER and MYSQL_PASSWORD before running this script.")

# -------------------------------
# Load Data
# -------------------------------
df = pd.read_csv('data/Employee.csv')

print("Original Shape:", df.shape)

# -------------------------------
# Data Cleaning
# -------------------------------

# Remove duplicates
df.drop_duplicates(inplace=True)

# Handle missing values
df.ffill(inplace=True)

# Standardize text
df['Education'] = df['Education'].str.lower().str.strip()
df['City'] = df['City'].str.lower().str.strip()
df['Gender'] = df['Gender'].str.lower().str.strip()
df['EverBenched'] = df['EverBenched'].str.lower().str.strip()



# Convert Yes/No → 1/0
df['EverBenched'] = df['EverBenched'].map({'yes': 1, 'no': 0})

# Fix data types
df['Age'] = df['Age'].astype(int)
df['PaymentTier'] = df['PaymentTier'].astype(int)


# Remove invalid values
df = df[df['Age'] > 18]
df = df[df['ExperienceInCurrentDomain'] >= 0]

# -------------------------------
# Feature Engineering
# -------------------------------
df['ExperienceLevel'] = df['ExperienceInCurrentDomain'].apply(
    lambda x: 'junior' if x < 2 else 'mid' if x < 5 else 'senior'
)


# -------------------------------
# Data Analysis
# -------------------------------

print("\nAttrition by Gender:")
print(df.groupby('Gender')['LeaveOrNot'].mean())

print("\nAttrition by City:")
print(df.groupby('City')['LeaveOrNot'].mean())

print("\nAttrition by Experience Level:")
print(df.groupby('ExperienceLevel')['LeaveOrNot'].mean())



# -------------------------------
# Data Quality Score
# -------------------------------
total = df.size
missing = df.isnull().sum().sum()
score = ((total - missing) / total) * 100

print(f"\nData Quality Score: {score:.2f}%")

# -------------------------------
# SQL INSERT (ADD HERE 🔥)
# -------------------------------


conn = mysql.connector.connect(
    host=os.environ.get("MYSQL_HOST", "localhost"),
    user=mysql_user,
    password=mysql_password,
    database=os.environ.get("MYSQL_DATABASE", "employee_project")
)

cursor = conn.cursor()

for i, row in df.iterrows():
    cursor.execute("""
        INSERT INTO employees 
        (education, joining_year, city, payment_tier, age, gender, ever_benched, experience, leave_or_not, experience_level)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, tuple(row))

conn.commit()


# -------------------------------
# Save Clean Data
# -------------------------------
df.to_excel('output/cleaned_data.xlsx', index=False)

print("\n✅ Cleaning & Analysis Completed!")