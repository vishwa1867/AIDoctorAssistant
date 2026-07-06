import pickle
import os

treatment_map = {
    "Viral Fever": [
        "Rest and hydration",
        "Paracetamol for fever",
        "Avoid cold drinks",
        "Light diet"
    ],
    "Dengue": [
        "Immediate hospitalization",
        "IV fluids",
        "Platelet monitoring",
        "No aspirin or ibuprofen"
    ],
    "Typhoid": [
        "Antibiotics (Ciprofloxacin)",
        "Rest",
        "Boiled water only",
        "Soft diet"
    ],
    "Malaria": [
        "Antimalarial drugs",
        "Rest",
        "Hydration",
        "Hospitalization if severe"
    ],
    "Pneumonia": [
        "Antibiotics",
        "Oxygen therapy if needed",
        "Rest",
        "Hospitalization"
    ],
    "Flu": [
        "Rest",
        "Fluids",
        "Paracetamol",
        "Antiviral if severe"
    ],
    "Allergy": [
        "Antihistamines",
        "Avoid allergens",
        "Topical creams if rash",
        "Consult doctor if severe"
    ],
    "Acidity": [
        "Antacids",
        "Avoid spicy food",
        "Small frequent meals",
        "Avoid lying down after eating"
    ],
    "Diabetes": [
        "Blood sugar monitoring",
        "Insulin or medication as prescribed",
        "Diet control",
        "Regular exercise"
    ],
    "Hypertension": [
        "BP medication as prescribed",
        "Low salt diet",
        "Regular exercise",
        "Stress management"
    ],
    "Jaundice": [
        "Rest",
        "High carb low fat diet",
        "Avoid alcohol completely",
        "Doctor consultation immediately"
    ],
    "Gastroenteritis": [
        "ORS fluids",
        "Light diet",
        "Rest",
        "Avoid dairy temporarily"
    ],
}

os.makedirs("../trained", exist_ok=True)

with open("S:/AIDoctorAssistant/ml-service/trained/treatment_map.pkl", "wb") as f:
    pickle.dump(treatment_map, f)

print("Treatment map saved!")