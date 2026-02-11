import os
from pdf_reader import extract_pdf_text
from csv_reader import load_resumes
from llm_skill_extractor import extract_skills_using_llm
from matcher import calculate_score
from database import save_result

JD_FOLDER = "data/jds"
RESUME_CSV = "data/resumes/Resume.csv"

# Load resumes (LIMITED for safety)
resumes = load_resumes(RESUME_CSV, limit=5)

# Process each JD
for jd_file in os.listdir(JD_FOLDER):
    if not jd_file.endswith(".pdf"):
        continue

    jd_path = os.path.join(JD_FOLDER, jd_file)
    jd_text = extract_pdf_text(jd_path)
    jd_skills = extract_skills_using_llm(jd_text)

    print(f"\nJob: {jd_file}")
    print("JD Skills:", jd_skills)

    for resume in resumes:
        resume_skills = extract_skills_using_llm(resume["text"])
        score, matched = calculate_score(resume_skills, jd_skills)

        result = {
            "job": jd_file,
            "resume_id": resume["id"],
            "score": score,
            "matched_skills": matched
        }

        save_result(result)

        print(f"Resume {resume['id']} → {score}% match")
