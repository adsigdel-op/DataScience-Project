
import requests
import pandas as pd

# API URL
url = "http://127.0.0.1:8000/patients"

# Get data from FastAPI
response = requests.get(url)

if response.status_code == 200:

    # Convert JSON into Python data
    patients = response.json()

    # Convert data into Pandas DataFrame
    df = pd.DataFrame(patients)

    print("Patient data retrieved successfully!")

    # Display first 10 records
    print("\nFirst 10 Patients:")
    print(df.head(10))

    # Display dataset dimensions
    print("\nDataset Shape:")
    print(df.shape)

else:
    print("Error:", response.status_code)


# 1. Average patient age
print("\nAverage Patient Age:")
print(df["age"].mean())

# 2. Total patients in each department
print("\nPatients by Department:")
print(df["department"].value_counts())

# 3. Average hospital bill
print("\nAverage Hospital Bill:")
print(df["bill_amount_npr"].mean())

# 4. Patient status count
print("\nPatient Status:")
print(df["status"].value_counts())

# 5. Patients staying more than 5 days
print("\nPatients with stay above 5 days:")
print(df[df["length_of_stay_days"] > 5])

# 6. Highest average bill by department
print("\nAverage Bill by Department:")
print(df.groupby("department")["bill_amount_npr"].mean())


import matplotlib.pyplot as plt

department_counts = df["department"].value_counts()

department_counts.plot(kind="bar")

plt.title("Patients by Department")
plt.xlabel("Department")
plt.ylabel("Number of Patients")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Patient Status Pie Chart

status_counts = df["status"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    status_counts,
    labels=status_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Patient Status Distribution")
plt.show()


# Patient Age Distribution Histogram

plt.figure(figsize=(8, 5))

plt.hist(df["age"], bins=10, edgecolor="black")

plt.title("Patient Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Patients")

plt.show()

