from utils import extract_text_from_pdf

def analyze_resume(file, job_desc):
    resume_text = extract_text_from_pdf(file)

    if not resume_text:
        return 0, ["Could not extract text from PDF"], []

    job_keywords = job_desc.lower().split()
    resume_words = resume_text.lower().split()

    matched = [word for word in job_keywords if word in resume_words]

    score = (len(matched) / len(job_keywords)) * 100 if job_keywords else 0

    suggestions = []

    if score < 50:
        suggestions.append("Add more relevant skills from job description")

    if "python" not in resume_words:
        suggestions.append("Include Python if relevant")

    return score, suggestions, matched