from pathlib import Path
import pandas as pd 

DATA = Path(__file__).parent / "jobs_sample.csv"

df = pd.read_csv(DATA) # Doc csv thanh mot DataFrame - Excel
print(df)
print(df.dtypes)
print(df.shape)

remote = df[df["hinh_thuc"] == "remote"]
print(len(remote)) # Dem so hang cua bang remote

print(df["thanh_pho"].value_counts())

df["ky_nang"] = df["ky_nang"].str.split(";") #split(";") cắt chuỗi ở chỗ có dấu ;
print(df["ky_nang"])

ky_nang = df["ky_nang"].explode().str.strip() # Kết quả được gán vào biến mới ky_nang, không ghi lại vào df. Lý do: df có 8 hàng, cột này giờ có 29 hàng, không nhét chung một bảng được.
print(ky_nang)

dem = ky_nang.value_counts()
print(dem)
print(dem.head(4))

print(df.groupby("hinh_thuc")["nam_hoc_toi_thieu"].mean())
# ["nam_hoc_toi_thieu"].mean(): trong mỗi nhóm, lấy cột năm học tối thiểu rồi tính trung bình. Cả dòng đọc là: "mỗi hình thức làm việc đòi trung bình năm mấy?"

OUT = Path(__file__).parent / "remote_jobs_pandas.json"
remote = df[df["hinh_thuc"] == "remote"]
remote.to_json(OUT, orient="records", force_ascii=False, indent=2)
print("Đã ghi", OUT.name)