import random
import pandas as pd
import numpy as np

ROLES = ["AI Engineer", "Data Analyst", "Data Scientist", "ML Engineer", "BI Analyst"]
LOCATIONS = ["Istanbul", "Ankara", "Izmir", "Remote", "London", "Berlin", "Amsterdam"]
LEVELS = ["Intern", "Junior", "Mid", "Senior"]

ROLE_SKILLS = {
    "AI Engineer": ["Python", "LLMs", "RAG", "FastAPI", "Docker", "Git", "SQL", "PyTorch"],
    "Data Analyst": ["SQL", "Excel", "Power BI", "Python", "Pandas", "Statistics", "Git"],
    "Data Scientist": ["Python", "SQL", "Pandas", "Scikit-learn", "Statistics", "Machine Learning", "Power BI"],
    "ML Engineer": ["Python", "PyTorch", "Docker", "Kubernetes", "Git", "FastAPI", "Machine Learning"],
    "BI Analyst": ["SQL", "Power BI", "Excel", "Tableau", "Statistics", "Python"]
}

def generate_jobs(n=600, seed=42):
    random.seed(seed)
    np.random.seed(seed)
    rows = []
    for i in range(1, n + 1):
        role = random.choice(ROLES)
        level = random.choices(LEVELS, weights=[12, 40, 32, 16])[0]
        skills = set(ROLE_SKILLS[role])
        all_skills = sorted(set(sum(ROLE_SKILLS.values(), [])))
        for s in all_skills:
            if random.random() < (0.10 if s not in skills else 0.25):
                skills.add(s)

        base = {"Intern": 18000, "Junior": 32000, "Mid": 52000, "Senior": 78000}[level]
        salary = max(12000, int(np.random.normal(base, base * 0.16)))
        rows.append({
            "job_id": i,
            "role": role,
            "level": level,
            "location": random.choice(LOCATIONS),
            "salary_monthly": salary,
            "skills": ", ".join(sorted(skills)),
        })
    return pd.DataFrame(rows)

if __name__ == "__main__":
    generate_jobs().to_csv("data/jobs.csv", index=False)
