import pandas as pd
import random

symptoms_list = [
    "fever", "cough", "headache", "fatigue", "nausea",
    "vomiting", "chest pain", "shortness of breath",
    "sore throat", "runny nose", "body ache", "dizziness"
]

diseases = {
    "Flu": ["fever", "cough", "fatigue", "body ache"],
    "Cold": ["cough", "sore throat", "runny nose"],
    "Migraine": ["headache", "nausea", "dizziness"],
    "COVID-19": ["fever", "cough", "shortness of breath"],
    "Food Poisoning": ["nausea", "vomiting", "fatigue"]
}

doctors = {
    "Flu": "General Physician",
    "Cold": "ENT Specialist",
    "Migraine": "Neurologist",
    "COVID-19": "Pulmonologist",
    "Food Poisoning": "Gastroenterologist"
}

rows = []

for _ in range(1000):
    disease = random.choice(list(diseases.keys()))
    symptom = random.choice(diseases[disease])
    severity = random.randint(1, 5)

    rows.append({
        "Symptom": symptom,
        "Disease": disease,
        "Severity (1-5)": severity,
        "Recommended Doctor": doctors[disease],
        "Urgency": "High" if severity >= 4 else "Medium" if severity == 3 else "Low"
    })

df = pd.DataFrame(rows)
df.to_csv("doctor-care-assistant/symptoms.csv", index=False)

print("✅ Dataset generated: data/symptoms.csv")
