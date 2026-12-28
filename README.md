# Job Posting Analyzer
 
Analyzes IT internship job postings: filters them by work mode, counts the most requested skills, queries them with SQL, and exports the results to JSON.
 
## Features
 
- Load and clean postings from CSV (trim spaces, split the skill list, convert numeric fields)
- Filter postings by work mode (onsite / remote / hybrid)
- Count and rank the most requested skills
- Count postings per city and the average minimum study year per work mode
- Export filtered postings to JSON (Vietnamese text kept readable)
- Load postings and company data into SQLite and answer questions with SQL (filtering, grouping, JOIN)
 
## Project structure
 
```
job_finding/
├── jobs_sample.csv          # input data: postings
├── companies.csv            # input data: company field and size
├── job_analyzer.py          # pure Python version
├── analyze_pandas.py        # pandas version
├── analyze_sql.py           # SQLite + SQL version
├── remote_jobs.json         # output: remote postings
├── hybrid_jobs.json         # output: hybrid postings
└── remote_jobs_pandas.json  # output: remote postings (pandas version)
```
 
## Setup
 
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
 
## Usage
 
```
python job_finding/job_analyzer.py
python job_finding/analyze_pandas.py
python job_finding/analyze_sql.py
```
 
## Implementations
 
| File | Approach |
|---|---|
| `job_finding/job_analyzer.py` | Pure Python (csv, loops, dict) |
| `job_finding/analyze_pandas.py` | pandas (same pipeline in about half the code) |
| `job_finding/analyze_sql.py` | SQLite + SQL (SELECT, WHERE, ORDER BY, GROUP BY, JOIN) |
 
The pure Python and pandas versions write identical JSON. The SQL version answers the same questions with queries and joins postings with company data, for example remote postings at companies under 100 employees.
 
## Sample results
 
Top 4 skills across 8 postings:
 
| Skill | Postings |
|---|---|
| Python | 7 |
| Git | 4 |
| LLM | 3 |
| SQL | 3 |
 
## Data
 
`jobs_sample.csv` holds 8 synthetic postings (fictional companies) with the columns `id, cong_ty, vi_tri, hinh_thuc, thanh_pho, ky_nang, nam_hoc_toi_thieu`. `companies.csv` holds the field (`linh_vuc`) and size (`quy_mo`) of each company. The SQLite database `jobs.db` is generated when the script runs and is not tracked by Git.
 
## Next steps
 
- Extract fields from raw posting text with an LLM
- Measure extraction accuracy against hand-labeled data