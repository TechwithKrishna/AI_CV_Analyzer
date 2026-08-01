import tempfile
from fastapi import FastAPI, UploadFile, File, Form

from parser.resume_parser import parse_resume
from models.ats_score import calculate_ats_score
from database.db import save_result

app = FastAPI()

@app.post("/analyze")
async def analyze(resume: UploadFile = File(...), jd_text: str = Form(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix="_" + resume.filename) as tmp:
        tmp.write(await resume.read())
        resume_text = parse_resume(tmp.name)

    result = calculate_ats_score(resume_text, jd_text)
    save_result(resume.filename, result["overall_score"])
    return result
