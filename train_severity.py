import pickle
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd
import random

random.seed(42)

symptoms = pickle.load(open("../trained/symptoms_list.pkl", "rb"))

severity_data = [
    {"disease": "Viral Fever", "severity": "Mild"},
    {"disease": "Flu", "severity": "Mild"},
    {"disease": "Allergy", "severity": "Mild"},
    {"disease": "Acidity", "severity": "Mild"},
    {"disease": "Hypertension", "severity": "Moderate"},
    {"disease": "Diabetes", "severity": "Moderate"},
    {"disease": "Gastroenteritis", "severity": "Moderate"},
    {"disease": "Typhoid", "severity": "Moderate"},
    {"disease": "Jaundice", "severity": "Moderate"},
    {"disease": "Dengue", "severity": "Critical"},
    {"disease": "Malaria", "severity": "Critical"},
    {"disease": "Pneumonia", "severity": "Critical"},
]

severity_map = {entry["disease"]: entry["severity"] for entry in severity_data}

with open("S:/AIDoctorAssistant/ml-service/trained/severity_map.pkl", "wb") as f:
    pickle.dump(severity_map, f)

print("Severity map saved!")