# JobLens AI — AI Job Market Intelligence Dashboard

> A portfolio-ready data + AI project that turns job-posting data into actionable skill-gap insights for aspiring AI/Data professionals.

## Why this project?

Instead of building another generic CRUD app, JobLens AI answers a practical question:

**“Which skills are actually appearing together in AI/Data job postings, and what should I learn next?”**

The dashboard combines data cleaning, exploratory analysis, skill extraction, scoring, and an interactive Streamlit interface.

## Features

- 📊 Job-market overview: roles, companies, locations and salary ranges
- 🧠 Skill frequency and co-occurrence analysis
- 🎯 Personalized skill-gap analysis
- 🔎 Role comparison: AI Engineer vs Data Analyst vs Data Scientist
- 📈 Experience-level and salary insights
- 🗺️ Location analysis
- ⚡ Interactive filters and charts
- 🧪 Synthetic dataset generator so the project runs without private data

## Tech Stack

Python · Pandas · NumPy · Scikit-learn · Streamlit · Plotly

## Project Structure

```text
joblens-ai/
├── app/
│   └── dashboard.py
├── data/
│   └── jobs.csv
├── src/
│   ├── data_generator.py
│   └── analytics.py
├── assets/
│   └── dashboard-preview.png
├── requirements.txt
└── README.md
```

## Quick Start

```bash
git clone <YOUR_GITHUB_REPO_URL>
cd joblens-ai
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
# .venv\Scripts\activate       # Windows

pip install -r requirements.txt
streamlit run app/dashboard.py
```

## Example Questions

The dashboard is designed to answer:

1. Which skills appear most often in AI/Data vacancies?
2. Which skills are common across multiple roles?
3. What skills are missing from my current profile?
4. Which role has the strongest overlap with my existing skills?
5. How do experience level and salary relate?

## Portfolio Value

This project demonstrates more than model training:

- translating a real career problem into a data problem
- cleaning and structuring semi-structured job data
- extracting skills from text
- creating business-facing KPIs
- building an interactive analytics product
- turning analysis into a recommendation

## Roadmap

- [ ] Add live job-board/API ingestion
- [ ] Add NLP-based skill extraction
- [ ] Add semantic similarity with embeddings
- [ ] Add ML salary prediction
- [ ] Deploy with Streamlit Community Cloud
- [ ] Add automated weekly market reports

## Disclaimer

The included dataset is synthetic and created for portfolio/demo purposes. It is not presented as a real-time representation of the job market.

## Author

Batuhan Aras — AI / Data enthusiast

LinkedIn: https://www.linkedin.com/in/batuhannaraas/
