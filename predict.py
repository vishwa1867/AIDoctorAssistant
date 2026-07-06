import pickle
import numpy as np

disease_model = pickle.load(open("trained/disease_model.pkl", "rb"))
label_encoder = pickle.load(open("trained/label_encoder.pkl", "rb"))
symptoms_list = pickle.load(open("trained/symptoms_list.pkl", "rb"))
severity_map = pickle.load(open("trained/severity_map.pkl", "rb"))
treatment_map = pickle.load(open("trained/treatment_map.pkl", "rb"))

def predict_disease(selected_symptoms: list):
    input_vector = [1 if s in selected_symptoms else 0 for s in symptoms_list]
    input_array = np.array(input_vector).reshape(1, -1)

    prediction = disease_model.predict(input_array)[0]
    probabilities = disease_model.predict_proba(input_array)[0]

    disease = label_encoder.inverse_transform([prediction])[0]

    top5_indices = np.argsort(probabilities)[::-1][:5]
    top5 = [
        {
            "disease": label_encoder.inverse_transform([i])[0],
            "confidence": round(probabilities[i] * 100, 2)
        }
        for i in top5_indices
    ]

    severity = severity_map.get(disease, "Unknown")
    treatment = treatment_map.get(disease, ["Consult a doctor"])

    return {
        "predicted_disease": disease,
        "confidence": round(probabilities[prediction] * 100, 2),
        "severity": severity,
        "treatment": treatment,
        "top5_predictions": top5
    }

def get_all_symptoms():
    return symptoms_list