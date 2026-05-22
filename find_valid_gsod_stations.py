import pandas as pd

# ✅ 1. 下载 NOAA 的 ISD 历史站点信息
url = "https://www1.ncdc.noaa.gov/pub/data/noaa/isd-history.csv"
print("➡️ 正在获取 isd-history.csv ...")
df = pd.read_csv(url)

# ✅ 2. 转换起止时间为日期类型
df['BEGIN'] = pd.to_datetime(df['BEGIN'], format='%Y%m%d', errors='coerce')
df['END'] = pd.to_datetime(df['END'], format='%Y%m%d', errors='coerce')

# ✅ 3. 筛选出 2005–2023 年间完整覆盖的站点
mask = (df['BEGIN'] <= '2005-01-01') & (df['END'] >= '2023-12-31')
df_valid = df.loc[mask].copy()

print(f"✅ 总共找到 {len(df_valid)} 个满足 2005–2023 覆盖要求的站点")

# ✅ 4. 从三个不同大陆（按国家代码）中随机选一个站点
regions = {
    'Europe': 'IS',         # 冰岛
    'Asia': 'TH',           # 泰国
    'SouthAmerica': 'AR',   # 阿根廷
}

chosen = []

for region, country_code in regions.items():
    sub = df_valid[df_valid['CTRY'] == country_code]
    if not sub.empty:
        selected = sub.sample(1).iloc[0]
        chosen.append({
            'region': region,
            'usaf': selected['USAF'],
            'wban': selected['WBAN'],
            'name': selected['STATION NAME'],
            'begin': selected['BEGIN'].date(),
            'end': selected['END'].date()
        })
    else:
        print(f"⚠️ 没找到来自 {country_code} 的站点（{region}）")

# ✅ 5. 输出结果
print("\n🎯 选出的三个站点如下：")
for item in chosen:
    print(f"{item['region']:<12} | {item['name']:<40} | {item['usaf']}-{item['wban']} | {item['begin']} ~ {item['end']}")
