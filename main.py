from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
import os

app = FastAPI()

database = []

class Interaction(BaseModel):
    doctor: str
    notes: str

@app.get("/", response_class=HTMLResponse)
def home():
    file_path = os.path.join(os.path.dirname(__file__), "index.html")
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

@app.post("/log")
def log(data: Interaction):

    text = data.notes.lower()

    keywords = []
    if "diabetes" in text:
        keywords.append("Diabetes")
    if "insulin" in text:
        keywords.append("Insulin")
    if "bp" in text:
        keywords.append("Blood Pressure")

    if "interested" in text:
        sentiment = "Positive"
        summary = f"Dr. {data.doctor} showed strong interest in {', '.join(keywords) or 'the product'} during the interaction."
        suggestion = "Schedule follow-up within 2 days with product samples."
    elif "not interested" in text:
        sentiment = "Negative"
        summary = f"Dr. {data.doctor} is currently not interested."
        suggestion = "Try a different product strategy next visit."
    else:
        sentiment = "Neutral"
        summary = f"A general discussion was held with Dr. {data.doctor}."
        suggestion = "Maintain relationship and follow up later."

    record = {
        "doctor": data.doctor,
        "notes": data.notes,
        "summary": summary,
        "keywords": keywords,
        "sentiment": sentiment,
        "suggestion": suggestion
    }

    database.append(record)

    return record

@app.get("/history")
def history():
    return database

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)