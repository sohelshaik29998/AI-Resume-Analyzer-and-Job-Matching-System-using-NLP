# ranking.py
# FINAL PROFESSIONAL CLEAN VERSION

from nlp_parser import extract_info
from analyzer import analyze_resume
from jobs import match_jobs


def rank_resumes(resume_texts):

    ranked_results = []

    for filename, text in resume_texts:

        data = extract_info(text)
        analysis = analyze_resume({
            **data,
            "gpa": data.get("gpa", "Not Found")
        })

        score = analysis["score"]

        # -----------------------
        # SCORE LIMIT
        # -----------------------
        if score > 100:
            score = 100

        # -----------------------
        # LEVEL
        # -----------------------
        if score >= 85:
            level = "Top Candidate"

        elif score >= 70:
            level = "Strong"

        elif score >= 55:
            level = "Average"

        else:
            level = "Beginner"

        jobs = data["jobs"] or match_jobs(text)
        if not jobs:
            jobs = ["General Roles"]

        ranked_results.append({
            "rank": 0,
            "filename": filename,
            "name": data["name"],
            "final_score": score,
            "level": level,
            "rating": analysis["rating"],
            "mistakes": analysis["mistakes"],
            "suggestions": analysis["suggestions"],
            "experience": data["experience"],
            "email": data["email"],
            "phone": data["phone"],
            "education": data["education"],
            "skills": data["skills"],
            "it_skills": data.get("it_skills", []),
            "non_it_skills": data.get("non_it_skills", []),
            "projects": data["projects"],
            "certifications": data["certifications"],
            "links": data["links"],
            "jobs": jobs,
            "predicted_role": data.get("predicted_role", "General Role")
        })

    # -----------------------
    # SORT
    # -----------------------
    ranked_results.sort(
        key=lambda x: x["final_score"],
        reverse=True
    )

    rank = 1

    for item in ranked_results:

        item["rank"] = rank
        rank += 1

    return ranked_results