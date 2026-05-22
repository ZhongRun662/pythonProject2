import os
import requests
import tarfile
import pandas as pd

# ✅ 稳定三站：以色列、泰国、阿根廷
stations = {
    "ben_gurion": "40180099999",
    "bhumibol_dam": "48377099999",
    "buenos_aires": "87576099999",
}

years = list(range(2005, 2024))

def download_tar(year):
    os.makedirs("data/raw", exist_ok=True)
    url = f"https://www.ncei.noaa.gov/data/global-summary-of-the-day/access/{year}/"
    return request_csv(year)

def request_csv(year):
    pass


import os, re, requests, pandas as pd
from io import StringIO

stations = {
    "ben_gurion": "40180099999",
    "bhumibol_dam": "48377099999",
    "buenos_aires": "87576099999",
}
years = list(range(2005, 2024))
BASE_URL = "https://www.ncei.noaa.gov/data/global-summary-of-the-day/access/{year}/"
os.makedirs("data/processed", exist_ok=True)

for name, code in stations.items():
    dfs = []
    print(f"\n🌍 处理站点：{name} ({code})")
    for y in years:
        page = requests.get(BASE_URL.format(year=y), timeout=60)
        if page.status_code != 200:
            print(f"⚠️ 年份页面无法访问：{y}")
            continue
        links = re.findall(r'href="(' + re.escape(code) + r'\.csv)"', page.text)
        if not links:
            print(f"⚠️ {y} 年无 {name}.csv")
            continue
        link = BASE_URL.format(year=y) + links[0]
        res = requests.get(link, timeout=120)
        if res.status_code != 200:
            print(f"⚠️ 下载失败 {y}")
            continue
        df = pd.read_csv(StringIO(res.text), parse_dates=["DATE"])
        dfs.append(df[["DATE", "TEMP"]])

    if not dfs:
        print(f"❌ {name} 无数据")
        continue

    df_all = pd.concat(dfs).sort_values("DATE")
    df_all = df_all.dropna(subset=["TEMP"])
    df_all["TEMP_C"] = (df_all["TEMP"] - 32) * 5 / 9
    df_final = df_all[["DATE", "TEMP_C"]]
    df_final = df_final[df_final["DATE"].between("2005-01-01", "2023-12-31")]
    df_final.to_csv(f"data/processed/{name}.csv", index=False)
    print(f"✅ 完成：{name}.csv，共{len(df_final)} 天")
