# Sample Data 

'''''

matched_skills = [
    "Python",
    "Machine Learning",
    "Git"
]

missing_skills = [
    "TensorFlow",
    "SQL",
    "Docker"
]

# Recommendation Database
recommendation_db = {
    "TensorFlow": "Learn TensorFlow and build one Deep Learning project.",
    "SQL": "Learn SQL (Joins, GROUP BY, Aggregate Functions) and add one SQL project.",
    "Docker": "Learn Docker basics and deploy one Python project.",
    "Git": "Practice Git branching and collaboration.",
    "OpenCV": "Build one Computer Vision project using OpenCV.",
    "NLP": "Build one NLP project such as spam detection or chatbot.",
    "Scikit-learn": "Practice ML algorithms using Scikit-learn."
}

print("===== RECOMMENDATIONS =====\n")

if len(missing_skills) == 0:
    print("Excellent! Your resume matches the job description.")
else:
    for skill in missing_skills:
        if skill in recommendation_db:
            print(f"• {recommendation_db[skill]}")
        else:
            print(f"• Learn {skill} and add it to your resume.")'''

def generate_recommendations(missing_skills):

    recommendations = []

    if "Docker" in missing_skills:
        recommendations.append(
            "Learn Docker and containerization."
        )

    if "SQL" in missing_skills:
        recommendations.append(
            "Improve your SQL skills and add SQL projects."
        )

    if "TensorFlow" in missing_skills:
        recommendations.append(
            "Build at least one TensorFlow project."
        )

    if "NLP" in missing_skills:
        recommendations.append(
            "Create an NLP project to strengthen your profile."
        )

    if "OpenCV" in missing_skills:
        recommendations.append(
            "Develop a Computer Vision project using OpenCV."
        )

    if "Git" in missing_skills:
        recommendations.append(
            "Learn Git and upload projects to GitHub."
        )

    if "Scikit-learn" in missing_skills:
        recommendations.append(
            "Practice ML models using Scikit-learn."
        )

    if "Model Evaluation" in missing_skills:
        recommendations.append(
            "Learn Accuracy, Precision, Recall, and F1-Score for evaluating ML models."
        )

    if "Pandas" in missing_skills:
        recommendations.append(
            "Improve your data analysis skills using Pandas."
        )

    if "NumPy" in missing_skills:
        recommendations.append(
            "Practice numerical computing using NumPy."
        )

    if "Machine Learning" in missing_skills:
        recommendations.append(
            "Strengthen your Machine Learning fundamentals and build more projects."
        )

    # Default recommendation
    if len(recommendations) == 0:
        recommendations.append(
            "Excellent! Your resume matches the job description."
        )

    return recommendations