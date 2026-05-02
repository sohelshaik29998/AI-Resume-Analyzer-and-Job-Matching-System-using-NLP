# app.py
# AI Resume Analyzer and Job Matching System using NLP

from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename
from PyPDF2 import PdfReader
from docx import Document

from ranking import rank_resumes

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf", "docx"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# -------------------------
# CHECK FILE
# -------------------------
def allowed_file(filename):

    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


# -------------------------
# READ PDF
# -------------------------
def read_pdf(file_path):
    text = ""
    try:
        reader = PdfReader(file_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    except:
        text = ""
    return text


# -------------------------
# READ DOCX
# -------------------------
def read_docx(file_path):
    text = ""
    try:
        doc = Document(file_path)
        for para in doc.paragraphs:
            if para.text:
                text += para.text + "\n"
    except:
        text = ""
    return text


# -------------------------
# HOME
# -------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -------------------------
# ANALYZE
# -------------------------
@app.route("/analyze", methods=["POST"])
def analyze():
    files = request.files.getlist("resume")

    if not files or files[0].filename == "":
        return render_template(
            "index.html",
            error="Upload PDF or DOCX resumes only."
        )

    resume_texts = []

    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            save_path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(save_path)

            extension = filename.rsplit(".", 1)[1].lower()
            if extension == "pdf":
                text = read_pdf(save_path)
            elif extension == "docx":
                text = read_docx(save_path)
            else:
                text = ""

            if text.strip():
                resume_texts.append((filename, text))

    if not resume_texts:
        return render_template(
            "index.html",
            error="No readable PDF or DOCX files found."
        )

    ranked_results = rank_resumes(resume_texts)
    return render_template(
        "index.html",
        ranked_results=ranked_results
    )


# -------------------------
# RUN
# -------------------------
if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )