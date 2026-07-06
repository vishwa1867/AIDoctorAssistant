from fastapi import FastAPI
import requests
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from predict import predict_disease, get_all_symptoms
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = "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"

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class SymptomsInput(BaseModel):
    symptoms: list[str]

@app.get("/health")
def health():
    return {"status": "ML service running"}

@app.get("/symptoms")
def symptoms():
    return {"symptoms": get_all_symptoms()}

@app.post("/predict")
def predict(data: SymptomsInput):
    result = predict_disease(data.symptoms)
    return result
class ExplainInput(BaseModel):
    disease: str
    severity: str
    treatment: list

@app.post("/explain")
def explain(data: ExplainInput):
    prompt = f"""
    You are a friendly medical assistant explaining to a patient in simple language.
    
    The patient has been diagnosed with: {data.disease}
    Severity: {data.severity}
    
    Write a warm, simple, reassuring explanation that:
    1. Explains what {data.disease} is in simple words
    2. Why they might be feeling this way
    3. What they can do at home right now
    4. When they should see a real doctor urgently
    
    Keep it friendly, simple, under 150 words. No medical jargon.
    """
    
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    body = {
        "model": "llama3-8b-8192",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.5
    }
    
    response = requests.post(GROQ_API_URL, headers=headers, json=body)
    content = response.json()["choices"][0]["message"]["content"]
    return {"explanation": content}