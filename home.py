import pandas as pd
import numpy as np
from datetime import datetime, timedelta

patients = pd.DataFrame({
    "patient_id": range(1, 301),
    "age": np.random.randint(1, 90, 300),
    "gender": np.random.choice(["Male", "Female"], 300),
    "insurance_type": np.random.choice(
        ["Private", "Government", "Self-pay"], 300)
})

patients.to_csv("patients.csv", index=False)

departments = ["Cardiology", "Orthopedics", "Pediatrics", "Emergency", "General"]

admissions = []

for i in range(1, 301):
    admit_date = datetime.now() - timedelta(days=np.random.randint(1, 60))
    discharge_date = admit_date + timedelta(days=np.random.randint(1, 10))

    admissions.append([
        i,
        i,
        np.random.choice(departments),
        admit_date.date(),
        discharge_date.date(),
        np.random.choice(["Emergency", "Scheduled"])
    ])

admissions_df = pd.DataFrame(admissions, columns=[
    "admission_id", "patient_id", "department",
    "admission_date", "discharge_date", "admission_type"
])

admissions_df.to_csv("admissions.csv", index=False)


doctors = pd.DataFrame({
    "doctor_id": range(1, 51),
    "department": np.random.choice(departments, 50),
    "available_hours": 8,
    "booked_hours": np.random.randint(3, 9, 50)
})

doctors.to_csv("doctors.csv", index=False)


beds = []

for i in range(1, 201):
    beds.append([
        i,
        np.random.choice(departments),
        np.random.choice([0, 1]),
        datetime.now().date()
    ])

beds_df = pd.DataFrame(beds, columns=[
    "bed_id", "department", "is_occupied", "record_date"
])

beds_df.to_csv("beds.csv", index=False)


outcomes = pd.DataFrame({
    "patient_id": range(1, 301),
    "outcome": np.random.choice(
        ["Recovered", "Improved", "Transferred", "Deceased"], 300),
    "readmitted_30_days": np.random.choice([0, 1], 300, p=[0.8, 0.2])
})

outcomes.to_csv("outcomes.csv", index=False)


