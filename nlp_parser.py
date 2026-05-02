# nlp_parser.py
# FINAL CLEAN PROFESSIONAL VERSION + INTERNSHIP / COMPANY / ROLE / IT-NONIT

import re
from skills import IT_SKILLS, NON_IT_SKILLS


def clean_line(x):
    return x.replace("•", "").replace("■", "").strip()


def normalize_link(link):
    link = link.strip().rstrip('.,;)"\'')
    if not link:
        return link
    if link.startswith("www."):
        link = "https://" + link
    if link.startswith("linkedin.com"):
        link = "https://" + link
    if link.startswith("github.com"):
        link = "https://" + link
    return link


def normalize_skill(skill):
    skill = skill.lower().strip()
    mapping = {
        "c++": "C++",
        "c": "C",
        "sql": "SQL",
        "html": "HTML",
        "css": "CSS",
        "ai": "AI",
        "ml": "ML",
        "git": "Git",
        "aws": "AWS",
        "azure": "Azure",
        "mysql": "MySQL",
        "mongodb": "MongoDB",
        "node.js": "Node.js",
        "fastapi": "FastAPI",
        "power bi": "Power BI",
        "machine learning": "Machine Learning",
        "data science": "Data Science",
        "business development": "Business Development",
        "ms office": "MS Office",
        "problem solving": "Problem Solving",
        "team work": "Teamwork",
        "customer support": "Customer Support"
    }
    return mapping.get(skill, skill.title())


def extract_gpa(text):
    gpa = "Not Found"
    lower_text = text.lower()

    match = re.search(r"(\d+(?:\.\d+)?)\s*(?:/\s*10|cgpa|gpa|percent|%)", lower_text)
    if match:
        try:
            value = float(match.group(1))
            full_match = match.group(0)
            if "percent" in full_match or "%" in full_match:
                if value > 10:
                    value = round(value / 10, 2)
            gpa = str(value)
        except ValueError:
            pass
        return gpa

    match = re.search(r"(\d+(?:\.\d+)?)\s*/\s*4(?:\.0)?", lower_text)
    if match:
        try:
            value = float(match.group(1))
            if value <= 4:
                gpa = str(round((value / 4) * 10, 2))
        except ValueError:
            pass

    return gpa


def get_section(lines, start_words, stop_words):

    data = []
    capture = False

    for line in lines:

        low = line.lower().strip()

        if any(word in low for word in start_words):
            capture = True
            continue

        if capture and any(word in low for word in stop_words):
            break

        if capture and line.strip():
            data.append(clean_line(line))

    return data


def extract_info(text):

    lines = text.split("\n")
    lower_text = text.lower()

    # --------------------------
    # NAME
    # --------------------------
    name = "Candidate"

    for line in lines[:8]:

        temp = clean_line(line)

        if (
            len(temp) > 2 and
            len(temp) < 35 and
            "@" not in temp and
            not any(c.isdigit() for c in temp)
        ):
            name = temp
            break

    # --------------------------
    # EMAIL
    # --------------------------
    email_match = re.search(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    email = email_match.group(0) \
        if email_match else "Not Found"

    # --------------------------
    # PHONE
    # --------------------------
    phone = "Not Found"
    phone_candidates = re.findall(
        r'(?:\+?\d[\d\-\s\(\)]{8,}\d)',
        text
    )
    for candidate in phone_candidates:
        digits = re.sub(r'\D', '', candidate)
        if 10 <= len(digits) <= 15:
            phone = candidate.strip()
            break

    # --------------------------
    # URLS / LINKS
    # --------------------------
    links = []

    url_patterns = [
        r'https?://[^\s\)\]\>\,]+',
        r'www\.[^\s\)\]\>\,]+',
        r'github\.com/[^\s\)\]\>\,]+',
        r'linkedin\.com/[^\s\)\]\>\,]+'
    ]

    for pattern in url_patterns:

        found = re.findall(pattern, text, flags=re.IGNORECASE)

        for item in found:
            item = normalize_link(item)
            links.append(item)

    if not links:
        for line in lines:
            low = line.lower()
            if "linkedin" in low or "github" in low:
                found = re.findall(
                    r'(?:https?://|www\.)[^\s\)\]\>\,]+|github\.com/[^\s\)\]\>\,]+|linkedin\.com/[^\s\)\]\>\,]+',
                    line,
                    flags=re.IGNORECASE
                )
                if found:
                    for item in found:
                        links.append(normalize_link(item))
                else:
                    if "linkedin" in low:
                        username = line.split(":")[-1].strip()
                        username = username.replace("linkedin.com/in/", "").replace("linkedin.com/", "").replace("www.", "").strip()
                        if username:
                            links.append("https://www.linkedin.com/in/" + username)
                    if "github" in low:
                        username = line.split(":")[-1].strip()
                        username = username.replace("github.com/", "").replace("www.", "").strip()
                        if username:
                            links.append("https://github.com/" + username)

    links = list(dict.fromkeys([link for link in links if link]))

    # --------------------------
    # EDUCATION
    # --------------------------
    edu_raw = get_section(
        lines,
        ["education"],
        ["projects", "skills", "experience",
         "certifications", "interests"]
    )

    education = []

    for line in edu_raw:

        low = line.lower()

        if any(word in low for word in [
            "university", "college",
            "institute", "b.tech",
            "btech", "engineering",
            "diploma", "mba",
            "mca", "b.arch",
            "cse", "ai", "ml",
            "ece", "civil",
            "mechanical", "qualification",
            "academic", "b.sc", "m.sc"
        ]):

            if len(line) <= 120:
                education.append(line)

    if not education:
        for line in lines:
            low = line.lower()
            if any(word in low for word in [
                "university", "college",
                "institute", "b.tech",
                "btech", "engineering",
                "diploma", "mba",
                "mca", "b.arch",
                "cse", "ai", "ml",
                "ece", "civil",
                "mechanical", "qualification",
                "academic", "b.sc", "m.sc"
            ]):
                if len(line) <= 120:
                    education.append(line)

    education = list(dict.fromkeys(education))[:5]

    # --------------------------
    # GPA / CGPA
    # --------------------------
    gpa = extract_gpa(text)

    # --------------------------
    # SKILLS
    # --------------------------
    it_skills = []
    non_it_skills = []

    for skill in IT_SKILLS:
        if skill in lower_text:
            normalized = normalize_skill(skill)
            if normalized not in it_skills:
                it_skills.append(normalized)

    for skill in NON_IT_SKILLS:
        if skill in lower_text:
            normalized = normalize_skill(skill)
            if normalized not in non_it_skills:
                non_it_skills.append(normalized)

    skills = list(dict.fromkeys(it_skills + non_it_skills))

    # --------------------------
    # PROJECTS
    # --------------------------
    project_raw = get_section(
        lines,
        ["projects"],
        ["skills", "education",
         "certifications",
         "interests"]
    )

    projects = []

    for line in project_raw:

        if "|" in line:

            projects.append(
                line.split("|")[0].strip()
            )

        elif (
            len(line) < 40 and
            not line.lower().startswith(
                (
                    "built",
                    "developed",
                    "implemented",
                    "designed"
                )
            )
        ):
            projects.append(line)

    projects = list(dict.fromkeys(projects))[:6]

    # --------------------------
    # CERTIFICATIONS
    # --------------------------
    cert_raw = get_section(
        lines,
        ["certifications",
         "coursework",
         "achievements"],
        ["interests", "links"]
    )

    certifications = []

    for line in cert_raw:

        if len(line) <= 65:
            certifications.append(line)

    certifications = list(
        dict.fromkeys(certifications)
    )[:8]

    # --------------------------
    # EXPERIENCE + COMPANY + ROLE + TYPE
    # --------------------------
    experience = "Fresher"
    internships = []
    companies = []
    roles = []

    exp_raw = get_section(
        lines,
        ["experience"],
        ["education", "projects",
         "skills", "certifications",
         "interests"]
    )

    for line in exp_raw:

        low = line.lower()

        if "intern" in low or "trainee" in low:
            internships.append(line)

        if "|" in line:
            parts = line.split("|")

            if len(parts) >= 2:
                companies.append(parts[0].strip())
                roles.append(parts[1].strip())

    if len(internships) > 0:
        experience = "Internship Experience"

    years = re.search(
        r'(\d+)\+?\s+years?',
        lower_text
    )

    if years:
        experience = years.group(1) + " Years"

    companies = list(dict.fromkeys(companies))[:4]
    roles = list(dict.fromkeys(roles))[:4]

    # --------------------------
    # JOB MATCHING
    # --------------------------
    jobs = []

    if "python" in lower_text:
        jobs.append("Python Developer")

    if "java" in lower_text:
        jobs.append("Java Developer")

    if any(word in lower_text for word in [
        "html","css","javascript",
        "react","node.js","django",
        "flask","fastapi"
    ]):
        jobs.append("Web Developer")

    if any(word in lower_text for word in [
        "sql","excel","power bi",
        "analytics","data analysis",
        "business intelligence","tableau"
    ]):
        jobs.append("Data Analyst")

    if any(word in lower_text for word in [
        "machine learning","ai",
        "artificial intelligence",
        "deep learning","nlp"
    ]):
        jobs.append("AI Engineer")

    if any(word in lower_text for word in [
        "business development","sales",
        "marketing","digital marketing",
        "business analyst"
    ]):
        jobs.append("Business / Sales Role")

    if any(word in lower_text for word in [
        "finance","accounting","accounts payable",
        "accounts receivable","tax"
    ]):
        jobs.append("Finance Role")

    if any(word in lower_text for word in [
        "human resources","hr","recruitment"
    ]):
        jobs.append("HR Role")

    if any(word in lower_text for word in [
        "operations","logistics","supply chain"
    ]):
        jobs.append("Operations Role")

    jobs = list(dict.fromkeys(jobs))

    predicted_role = "General Role"
    if jobs:
        predicted_role = jobs[0]
    elif roles:
        predicted_role = roles[0]

    # --------------------------
    return {

        "name": name,
        "email": email,
        "phone": phone,

        "links": links,

        "education": education,
        "skills": skills,
        "projects": projects,
        "certifications": certifications,

        "experience": experience,
        "internships": internships,
        "companies": companies,
        "roles": roles,
        "predicted_role": predicted_role,

        "jobs": jobs

    }