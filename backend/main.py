from fastapi import FastAPI, UploadFile, File, Form
import pandas as pd
from email_utils import send_email
from ai_utils import generate_summary
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API working"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...), email: str = Form(...)):

    df = pd.read_csv(file.file)
    data = df.to_string()

    summary = generate_summary(data)

    send_email(email, summary)

    return {
        "message": "Summary generated and emailed",
        "summary": summary
    }