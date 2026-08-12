import pandas as pd

def skill_counts(df):
    exploded = df.assign(skill=df["skills"].str.split(", ")).explode("skill")
    return exploded["skill"].value_counts().rename_axis("skill").reset_index(name="jobs")

def role_skill_matrix(df):
    exploded = df.assign(skill=df["skills"].str.split(", ")).explode("skill")
    return pd.crosstab(exploded["role"], exploded["skill"])

def skill_gap(user_skills, df, role):
    matrix = role_skill_matrix(df)
    counts = matrix.loc[role].sort_values(ascending=False)
    owned = {s.strip() for s in user_skills.split(",") if s.strip()}
    result = counts.reset_index()
    result.columns = ["skill", "job_count"]
    result["owned"] = result["skill"].isin(owned)
    result["priority"] = result["job_count"].rank(pct=True).round(2)
    return result.sort_values(["owned", "job_count"], ascending=[True, False])
