import pandas as pd
import random

# Possible values
symptoms = [
    "Fever", "Cough", "Headache", "Chest Pain", "Stomach Pain",
    "Back Pain", "Skin Rash", "Fatigue", "Nausea", "Vomiting",
    "Dizziness", "Sore Throat", "Joint Pain", "Anxiety", "Depression",
    "Shortness of Breath", "Blurred Vision", "Ear Pain", "Toothache"
]

departments = {
    "Fever": "General Physician",
    "Cough": "Pulmonology",
    "Headache": "Neurology",
    "Chest Pain": "Cardiology",
    "Stomach Pain": "Gastroenterology",
    "Back Pain": "Orthopedics",
    "Skin Rash": "Dermatology",
    "Fatigue": "General Physician",
    "Nausea": "Gastroenterology",
    "Vomiting": "Gastroenterology",
    "Dizziness": "ENT",
    "Sore Throat": "ENT",
    "Joint Pain": "Orthopedics",
    "Anxiety": "Psychiatry",
    "Depression": "Psychiatry",
    "Shortness of Breath": "Pulmonology",
    "Blurred Vision": "Ophthalmology",
    "Ear Pain": "ENT",
    "Toothache": "Dentistry"
}

urgency_levels = ["Low", "Medium", "High"]

# Generate data
data = []

for _ in range(1000):
    symptom = random.choice(symptoms)
    department = departments[symptom]
    urgency = random.choice(urgency_levels)

    data.append([symptom, department, urgency])

# Create DataFrame
df = pd.DataFrame(data, columns=["symptom", "department", "urgency"])

# Save to CSV
df.to_csv("symptoms.csv", index=False)

print("✅ symptoms.csv created with 1000 rows")
