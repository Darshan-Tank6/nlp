# fastapi_server.py
from fastapi import FastAPI, Request
from pydantic import BaseModel
import spacy
import dateparser
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow CORS for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

nlp = spacy.load("leave_nlp_model")  # replace with your actual path

class EmailText(BaseModel):
    text: str

@app.post("/extract")
def extract_entities(email: EmailText):
    doc = nlp(email.text)
    result = {}
    for ent in doc.ents:
        if ent.label_ in ["FROM_DATE", "TO_DATE"]:
            parsed = dateparser.parse(ent.text)
            if parsed:
                result[ent.label_] = parsed.strftime("%Y-%m-%d")
            else:
                result[ent.label_] = ent.text
        else:
            result[ent.label_] = ent.text
    return result
