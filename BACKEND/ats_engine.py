import pandas as pd
from BACKEND.recomendations import generate_recommendations


def analyze_resume(resume_data, job_description_path):

    # Read Job Description
    with open(job_description_path, "r") as file:
        job_description = file.read()

    # Read Skills Dataset
    skills_df = pd.read_csv("DATASETS/skills.csv")

    skills_db = skills_df["skill"].tolist()

    jd_skills = []

    job_description_lower = job_description.lower()

    for skill in skills_db:
        if skill.lower() in job_description_lower:
            jd_skills.append(skill)

    # Resume Skills
    resume_skills = resume_data["skills"]

    matched_skills = []
    missing_skills = []

    for skill in jd_skills:

        if skill in resume_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    # ATS Score
    total_skills = len(jd_skills)

    matched = len(matched_skills)

    ats_score = (matched / total_skills) * 100 if total_skills > 0 else 0

    # Recommendations
    recommendations = generate_recommendations(missing_skills)

    ats_report = {
        "ats_score": ats_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "recommendations": recommendations
    }

    return ats_report