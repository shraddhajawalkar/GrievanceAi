from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="GrievanceAi API")

class Grievance(BaseModel):
    user_name: str
    description: str

@app.get("/")
def home():
    return {"message": "GrievanceAi is running"}

@app.post("/submit-grievance")
def submit_grievance(item: Grievance):
    return {
        "status": "Submitted",
        "user": item.user_name,
        "description": item.description
    }
