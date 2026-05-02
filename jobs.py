def match_jobs(text):
    text = text.lower()

    jobs = []

    if "python" in text:
        jobs.append("Python Developer")

    if "html" in text or "css" in text or "javascript" in text:
        jobs.append("Web Developer")

    if "sql" in text or "excel" in text:
        jobs.append("Data Analyst")

    if "machine learning" in text or "ai" in text:
        jobs.append("AI Engineer")

    if not jobs:
        jobs.append("General Graduate Roles")

    return jobs