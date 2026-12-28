import csv
import json
from pathlib import Path 

DATA = Path(__file__).parent / "jobs_sample.csv"
OUT = Path(__file__).parent / "remote_jobs.json"

def filter_jobs(jobs, hinh_thuc):
    ket_qua = []
    for job in jobs:
        if job["hinh_thuc"] == hinh_thuc:
            ket_qua.append(job)
    return ket_qua

def load_jobs(path):
    jobs = []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f) 
        for row in reader:
            for key in row:
                row[key] = row[key].strip()
            ky_nang = []
            for s in row["ky_nang"].split(";"):
                ky_nang.append(s.strip())
            row["ky_nang"] = ky_nang
            row["id"] = int(row["id"])
            row["nam_hoc_toi_thieu"] = int(row["nam_hoc_toi_thieu"])
            jobs.append(row)
    return jobs

def save_json(data, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def count_skills(jobs):
    dem = {}
    for job in jobs:
        for skill in job["ky_nang"]:
            dem[skill] = dem.get(skill, 0) + 1
    return dem

def lay_so_lan(cap):
    return cap[1]

def top_skills(dem, n):
    cac_cap = list(dem.items())
    cac_cap.sort(key=lay_so_lan, reverse=True) # dao nguoc 
    return cac_cap[:n]

if __name__ == "__main__":
    jobs = load_jobs(DATA)
    print(len(jobs))

    remote = filter_jobs(jobs, "remote")
    hybrid = filter_jobs(jobs, "hybrid")
    print(len(remote), len(hybrid))

    save_json(remote, OUT)
    save_json(hybrid, Path(__file__).parent / "hybrid_jobs.json")
    print("Đã ghi", OUT.name)
    dem = count_skills(jobs)
    print(dem)
    print(top_skills(dem, 4))