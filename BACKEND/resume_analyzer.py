from pypdf import PdfReader
import pandas as pd
import re
import json
import os


def analyze_resume_data(pdf_path):

    # ==========================
    # READ RESUME PDF
    # ==========================

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    clean_text = text.lower().replace(" ", "")

    # ==========================
    # CONTACT EXTRACTION
    # ==========================

    lines = text.split("\n")

    name = lines[0].replace(" ", "")

    email = re.findall(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        clean_text
    )

    phone = re.findall(
        r'\+91[-]?\d{10}',
        clean_text
    )

    github = re.findall(
        r'https://github\.com/[^\s|]+',
        clean_text
    )

    linkedin = re.findall(
        r'https://www\.linkedin\.com/[^\s|]+',
        clean_text
    )

    # ==========================
    # SKILLS
    # ==========================

    skills_df = pd.read_csv("DATASETS/skills.csv")

    skills_db = skills_df["skill"].tolist()

    found_skills = []

    for skill in skills_db:

        skill_clean = skill.lower().replace(" ", "")

        if skill_clean in clean_text:
            found_skills.append(skill)

    found_skills = list(set(found_skills))

    # ==========================
    # JSON
    # ==========================

    resume_data = {
        "name": name,
        "email": email[0] if email else "Not Found",
        "phone": phone[0] if phone else "Not Found",
        "github": github[0] if github else "Not Found",
        "linkedin": linkedin[0] if linkedin else "Not Found",
        "skills": found_skills
    }

    output_path = os.path.join(
        "BACKEND",
        "OUTPUT",
        "resume_data.json"
    )

    with open(output_path, "w") as file:
        json.dump(resume_data, file, indent=4)

    return resume_data