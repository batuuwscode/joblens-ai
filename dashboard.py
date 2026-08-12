import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))

import streamlit as st
import pandas as pd
import plotly.express as px
from src.data_generator import generate_jobs
from src.analytics import skill_counts, skill_gap

st.set_page_config(page_title="JobLens AI", page_icon="🎯", layout="wide")

st.title("🎯 JobLens AI")
st.caption("AI-powered job market intelligence for your next career move")

@st.cache_data
def load_data():
    path = Path("data/jobs.csv")
    if path.exists():
        return pd.read_csv(path)
    return generate_jobs()

df = load_data()

with st.sidebar:
    st.header("Filters")
    roles = st.multiselect("Role", sorted(df.role.unique()), default=sorted(df.role.unique()))
    levels = st.multiselect("Experience", sorted(df.level.unique()), default=sorted(df.level.unique()))
    locations = st.multiselect("Location", sorted(df.location.unique()), default=sorted(df.location.unique()))

filtered = df[df.role.isin(roles) & df.level.isin(levels) & df.location.isin(locations)]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Job postings", f"{len(filtered):,}")
c2.metric("Unique roles", filtered.role.nunique())
c3.metric("Top skill", skill_counts(filtered).iloc[0]["skill"])
c4.metric("Avg. monthly salary", f"₺{filtered.salary_monthly.mean():,.0f}")

left, right = st.columns(2)

with left:
    st.subheader("Most requested skills")
    sc = skill_counts(filtered).head(12)
    fig = px.bar(sc.sort_values("jobs"), x="jobs", y="skill", orientation="h",
                 title="Skill demand across selected postings")
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Role distribution")
    rc = filtered.role.value_counts().reset_index()
    rc.columns = ["role", "jobs"]
    fig = px.pie(rc, values="jobs", names="role", hole=.45)
    st.plotly_chart(fig, use_container_width=True)

st.subheader("💡 Personal Skill Gap")
role = st.selectbox("Target role", sorted(df.role.unique()))
user_skills = st.text_input(
    "Your current skills (comma separated)",
    "Python, SQL, Pandas, Git"
)
gap = skill_gap(user_skills, filtered, role)
missing = gap[~gap.owned].head(8)

g1, g2 = st.columns([1, 2])
with g1:
    overlap = 1 - (len(missing) / max(len(gap), 1))
    st.metric("Profile overlap", f"{overlap:.0%}")
    st.write("Highest-priority missing skills:")
with g2:
    st.dataframe(missing[["skill", "job_count", "priority"]], use_container_width=True, hide_index=True)

st.subheader("💰 Salary by experience")
salary = filtered.groupby("level", as_index=False)["salary_monthly"].mean()
fig = px.bar(salary, x="level", y="salary_monthly", text_auto=".0f")
st.plotly_chart(fig, use_container_width=True)

st.divider()
st.caption("Demo dataset is synthetic. Built as a portfolio project by Batuhan Aras.")
