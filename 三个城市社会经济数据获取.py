import requests
import pandas as pd
import time

# 三个国家与城市映射
countries = {
    "Ben Gurion": "ISR",         # Israel
    "Bhumibol Dam": "THA",       # Thailand
    "Buenos Aires": "ARG",       # Argentina
}

# 世界银行指标代码（你老师指定）
indicators = {
    "SP.POP.TOTL": "Population",              # 总人口
    "NY.GDP.MKTP.CD": "GDP_USD",              # GDP（美元）
    "SP.URB.TOTL.IN.ZS": "UrbanizationRate"   # 城市化率（%）
}

# 目标年份
years = list(range(2005, 2024))

# 存储所有结果
records = []

print("📡 正在从世界银行 API 爬取数据...\n")

for city, iso_code in countries.items():
    for ind_code, ind_name in indicators.items():
        url = f"http://api.worldbank.org/v2/country/{iso_code}/indicator/{ind_code}?format=json&per_page=1000"

        try:
            resp = requests.get(url)
            data = resp.json()[1]  # API返回结构：[元数据, 实际数据列表]

            for entry in data:
                year = int(entry["date"])
                if year in years:
                    records.append({
                        "Year": year,
                        "City": city,
                        ind_name: entry["value"]
                    })

            time.sleep(0.5)  # 避免过快访问被封

        except Exception as e:
            print(f"❌ 失败：{city} - {ind_code}，原因：{e}")

# 构建 DataFrame
df = pd.DataFrame(records)

# 按年 + 城市分组合并（指标列展开）
df_final = df.pivot_table(index=["Year", "City"], values=list(indicators.values()), aggfunc="first").reset_index()

# 保存为 CSV
df_final.to_csv("三城市_世界银行API爬取数据_2005_2023.csv", index=False, encoding="utf-8-sig")
print("\n✅ 爬取完成，数据已保存为：三城市_世界银行API爬取数据_2005_2023.csv")
