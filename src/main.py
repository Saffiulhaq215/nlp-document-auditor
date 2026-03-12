from fastapi import FastAPI
from pydantic import BaseModel
from src.nlp_engine import DocumentAuditor

app = FastAPI(title="Professional NLP Auditor")
auditor = DocumentAuditor()

class DocRequest(BaseModel):
    content: str

@app.get("/")
def health_check():
    return {"status": "NLP Engine Online"}

@app.post("/audit")
def perform_audit(request: DocRequest):
    return auditor.audit(request.content)