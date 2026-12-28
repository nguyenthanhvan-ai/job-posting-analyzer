import sqlite3
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent / "jobs_sample.csv"
DB = Path(__file__).parent / "jobs.db"

df = pd.read_csv(DATA)

conn = sqlite3.connect(DB) # Mở kết nối tới file jobs.db
df.to_sql("jobs", conn, if_exists="replace", index=False) # Đổ bảng pandas vào cơ sở dữ liệu
cur = conn.cursor() # Tạo con trỏ (cursor)

cur.execute("SELECT cong_ty, vi_tri FROM jobs")
for row in cur.fetchall():
    print(row)

cur.execute("SELECT cong_ty, vi_tri FROM jobs WHERE hinh_thuc = 'remote'")
print(cur.fetchall())

cur.execute("SELECT vi_tri, nam_hoc_toi_thieu FROM jobs WHERE nam_hoc_toi_thieu <= 2 AND thanh_pho = 'TP.HCM'")
print(cur.fetchall())

cur.execute("SELECT vi_tri, nam_hoc_toi_thieu FROM jobs ORDER BY nam_hoc_toi_thieu DESC")
print(cur.fetchall())

cur.execute("SELECT hinh_thuc, COUNT(*) FROM jobs GROUP BY hinh_thuc")
print(cur.fetchall())

cur.execute("SELECT hinh_thuc, AVG(nam_hoc_toi_thieu) FROM jobs GROUP BY hinh_thuc")
print(cur.fetchall())

cur.execute("SELECT thanh_pho, COUNT(*) AS so_tin FROM jobs GROUP BY thanh_pho ORDER BY so_tin DESC")
print(cur.fetchall())

companies = pd.read_csv(Path(__file__).parent / "companies.csv")
companies.to_sql("companies", conn, if_exists="replace", index=False)

cur.execute("""
    SELECT jobs.vi_tri, jobs.cong_ty, companies.quy_mo
    FROM jobs
    JOIN companies ON jobs.cong_ty = companies.cong_ty
""")

for row in cur.fetchall():
    print(row)

cur.execute("""
    SELECT jobs.vi_tri, companies.quy_mo
    FROM jobs
    JOIN companies ON jobs.cong_ty = companies.cong_ty
    WHERE jobs.hinh_thuc = 'remote' AND companies.quy_mo < 100
""")
print(cur.fetchall())

merged = df.merge(companies, on="cong_ty")
print(merged[["vi_tri", "cong_ty", "quy_mo"]])

conn.close()