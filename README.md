# Job Posting Analyzer

Analyzes IT internship job postings: filters them by work mode and minimum year
of study, and counts the most requested skills.

**Status: v0.** Runs on 8 synthetic sample postings (`jobs_sample.csv`).
Next version: use an LLM to extract structured data from real postings,
store them in SQLite, and measure extraction accuracy on a hand-labeled test set.

## Run

    python job_finding/job_analyzer.py

## Output

- `remote_jobs.json`, `hybrid_jobs.json`: filtered postings
- Skill counts and the top skills, printed to the terminal

## Implementations

| File | Approach |
|---|---|
| `job_finding/job_analyzer.py` | Pure Python (csv, loops, dict) |
| `job_finding/analyze_pandas.py` | pandas (same pipeline in ~half the code) |

Both produce the same results; the pure-Python version shows what pandas does under the hood.