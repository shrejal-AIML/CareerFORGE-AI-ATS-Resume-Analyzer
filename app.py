import os
from flask import Flask, render_template, request

from BACKEND.resume_parser import parse_resume
from BACKEND.contact_extractor import extract_contact
from BACKEND.resume_analyzer import analyze_resume_data
from BACKEND.ats_engine import analyze_resume

app = Flask(__name__)

# Upload Folder
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ==========================
# Home Page
# ==========================
@app.route("/")
def home():
    return render_template("index.html")


# ==========================
# Analyze Resume
# ==========================
@app.route("/analyze", methods=["POST"])
def analyze():

    # Get Uploaded Resume
    uploaded_file = request.files["resume"]

    filename = uploaded_file.filename

    save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    uploaded_file.save(save_path)

    print("\n========== RESUME SAVED ==========\n")
    print(save_path)

    # Resume Parser
    resume_text = parse_resume(save_path)

    print("\n========== RESUME TEXT ==========\n")
    print(resume_text)

    # Contact Extractor
    contact_details = extract_contact(save_path)

    print("\n========== CONTACT DETAILS ==========\n")
    print(contact_details)

    # Resume Analyzer
    resume_data = analyze_resume_data(save_path)

    print("\n========== RESUME DATA ==========\n")
    print(resume_data)

    # Job Role
    job_role = request.form["job_role"]

    print("\nSelected Job Role:", job_role)

    # Select Job Description
    if job_role == "Machine Learning Intern":
        job_description_path = "DATASETS/job_descriptions/ml_intern.txt"

    elif job_role == "Data Analyst":
        job_description_path = "DATASETS/job_descriptions/data_analyst.txt"

    elif job_role == "NLP Engineer":
        job_description_path = "DATASETS/job_descriptions/nlp_engineer.txt"

    # ATS Engine
    ats_report = analyze_resume(
        resume_data,
        job_description_path
    )

    print("\n========== ATS REPORT ==========\n")
    print(ats_report)

    # Show Result Page
    return render_template(
        "result.html",
        resume_data=resume_data,
        ats_report=ats_report
    )


# ==========================
# Run Flask
# ==========================
if __name__ == "__main__":
    app.run(debug=True)