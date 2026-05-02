# NEXT UPGRADE: analyzer.py
# Better Education Scoring + College Weightage + Degree Weightage

def analyze_resume(data):

    score = 0
    mistakes = []
    suggestions = []

    # -----------------------------------
    # CONTACT
    # -----------------------------------
    if data["email"] != "Not Found":
        score += 10
    else:
        mistakes.append("Email Missing")

    if data["phone"] != "Not Found":
        score += 10
    else:
        mistakes.append("Phone Missing")

    if len(data["links"]) >= 1:
        score += 8
    else:
        suggestions.append("Add LinkedIn / GitHub")

    # -----------------------------------
    # EDUCATION SCORE
    # -----------------------------------
    edu = " ".join(data["education"]).lower()

    if len(data["education"]) >= 1:
        score += 8
    else:
        mistakes.append("Education Missing")

    # Top Colleges
    if any(x in edu for x in [

        "iit",
        "nit",
        "iiit",
        "anna university",
        "jntu",
        "srm",
        "vit"

    ]):
        score += 8

    # Degree Bonus
    if any(x in edu for x in [

        "b.tech",
        "btech",
        "b.e",
        "be"

    ]):
        score += 5

    if any(x in edu for x in [

        "mba",
        "mca",
        "m.tech"

    ]):
        score += 4

    if any(x in edu for x in [

        "b.arch",
        "architecture"

    ]):
        score += 5

    # -----------------------------------
    # GPA
    # -----------------------------------
    if data["gpa"] != "Not Found":

        try:
            gpa = float(data["gpa"])

            if gpa >= 8.5:
                score += 10
            elif gpa >= 7:
                score += 7
            else:
                score += 4

        except:
            pass

    # -----------------------------------
    # SKILLS
    # -----------------------------------
    count = len(data["skills"])

    if count >= 10:
        score += 25
    elif count >= 7:
        score += 20
    elif count >= 4:
        score += 14
    elif count >= 1:
        score += 8
    else:
        mistakes.append("Skills Missing")

    # -----------------------------------
    # EXPERIENCE
    # -----------------------------------
    exp = data["experience"]

    if "Years" in exp:
        score += 15
    elif exp == "Experienced":
        score += 12
    elif exp == "Internship Experience":
        score += 8

    # -----------------------------------
    # PROJECTS
    # -----------------------------------
    p = len(data["projects"])

    if p >= 4:
        score += 18
    elif p >= 2:
        score += 12
    elif p == 1:
        score += 7
    else:
        mistakes.append("Projects Missing")

    # -----------------------------------
    # CERTIFICATIONS
    # -----------------------------------
    c = len(data["certifications"])

    if c >= 3:
        score += 10
    elif c >= 1:
        score += 6

    # -----------------------------------
    # LIMIT
    # -----------------------------------
    if score > 100:
        score = 100

    if score < 0:
        score = 0

    # -----------------------------------
    # RATING
    # -----------------------------------
    if score >= 90:
        rating = "Excellent"
    elif score >= 75:
        rating = "Very Good"
    elif score >= 60:
        rating = "Good"
    elif score >= 45:
        rating = "Average"
    else:
        rating = "Needs Improvement"

    return {

        "score": score,
        "rating": rating,
        "mistakes": mistakes,
        "suggestions": suggestions

    }