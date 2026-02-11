import csv

def load_resumes(csv_path, limit=10):
    resumes = []
    with open(csv_path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader):
            resumes.append({
                "id": row["ID"],
                "text": row["Resume_str"],
                "category": row["Category"]
            })
            if i + 1 >= limit:
                break
    return resumes
