import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import pickle
import os
import random

symptoms = [
    'itching','skin_rash','nodal_skin_eruptions','continuous_sneezing','shivering',
    'chills','joint_pain','stomach_pain','acidity','ulcers_on_tongue','muscle_wasting',
    'vomiting','burning_micturition','spotting_urination','fatigue','weight_gain',
    'anxiety','cold_hands_and_feets','mood_swings','weight_loss','restlessness',
    'lethargy','patches_in_throat','irregular_sugar_level','cough','high_fever',
    'sunken_eyes','breathlessness','sweating','dehydration','indigestion','headache',
    'yellowish_skin','dark_urine','nausea','loss_of_appetite','pain_behind_the_eyes',
    'back_pain','constipation','abdominal_pain','diarrhoea'
]

data = [
    {"disease": "Viral Fever", "symptoms": ["high_fever","headache","fatigue","sweating","chills"]},
    {"disease": "Dengue", "symptoms": ["high_fever","headache","pain_behind_the_eyes","joint_pain","nausea","vomiting"]},
    {"disease": "Typhoid", "symptoms": ["high_fever","headache","nausea","constipation","abdominal_pain","fatigue"]},
    {"disease": "Malaria", "symptoms": ["chills","high_fever","sweating","headache","nausea","vomiting","fatigue"]},
    {"disease": "Pneumonia", "symptoms": ["cough","high_fever","breathlessness","fatigue","sweating"]},
    {"disease": "Flu", "symptoms": ["cough","high_fever","headache","fatigue","chills","sweating","muscle_wasting"]},
    {"disease": "Allergy", "symptoms": ["itching","skin_rash","continuous_sneezing","shivering","fatigue"]},
    {"disease": "Acidity", "symptoms": ["acidity","indigestion","stomach_pain","headache","nausea","vomiting"]},
    {"disease": "Diabetes", "symptoms": ["fatigue","weight_loss","irregular_sugar_level","lethargy","restlessness","anxiety"]},
    {"disease": "Hypertension", "symptoms": ["headache","fatigue","anxiety","restlessness","loss_of_appetite"]},
    {"disease": "Jaundice", "symptoms": ["yellowish_skin","dark_urine","nausea","loss_of_appetite","fatigue","abdominal_pain"]},
    {"disease": "Gastroenteritis", "symptoms": ["diarrhoea","vomiting","abdominal_pain","nausea","dehydration","fatigue"]},
]

random.seed(42)
rows = []

for _ in range(50):
    for entry in data:
        row = {s: 0 for s in symptoms}
        for s in entry["symptoms"]:
            if s in row:
                row[s] = 1
        extras = random.sample([s for s in symptoms if s not in entry["symptoms"]], 2)
        for e in extras:
            row[e] = random.randint(0, 1)
        row["disease"] = entry["disease"]
        rows.append(row)

df = pd.DataFrame(rows)
X = df[symptoms]
y = df["disease"]

le = LabelEncoder()
y_encoded = le.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

accuracy = accuracy_score(y_test, model.predict(X_test))
print(f"Disease Model Accuracy: {accuracy * 100:.2f}%")

os.makedirs("S:/AIDoctorAssistant/ml-service/trained", exist_ok=True)

with open("S:/AIDoctorAssistant/ml-service/trained/disease_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("S:/AIDoctorAssistant/ml-service/trained/label_encoder.pkl", "wb") as f:
    pickle.dump(le, f)

with open("S:/AIDoctorAssistant/ml-service/trained/symptoms_list.pkl", "wb") as f:
    pickle.dump(symptoms, f)

print("Disease model saved!")