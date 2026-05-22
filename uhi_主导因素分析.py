# -*- coding:utf-8 -*-
"""
脚本名称：uhi_主导因素_含季节分析.py
功能：识别城市热岛效应的主导社会经济因素，结合季节差异进行可视化分析
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 设置中文字体（需系统支持 SimHei）
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False

# ========== 文件路径配置 ==========
uhi_file = "热岛强度_年均.csv"  # 年均热岛强度数据
socio_file = "三城市_世界银行API爬取数据_2005_2023.csv"  # 世界银行指标
season_file = "热岛强度_季节.csv"  # 各季节热岛强度

# ========== 数据读取 ==========
df_uhi = pd.read_csv(uhi_file)
df_socio = pd.read_csv(socio_file)
df_season = pd.read_csv(season_file)

# 合并年均UHI和社会经济数据
df = pd.merge(df_uhi, df_socio, on=["City", "Year"])
if "UHI_x" in df.columns:
    df = df.rename(columns={"UHI_x": "UHI"}).drop(columns=["UHI_y"])

# 特征标准化
features = ["Population", "GDP_USD", "UrbanizationRate"]
scaler = StandardScaler()
df_scaled = df.copy()
df_scaled[features] = scaler.fit_transform(df_scaled[features])

# ========== 图表7：多元线性回归 ==========
X = df_scaled[features]
y = df_scaled["UHI"]
reg = LinearRegression().fit(X, y)
coefs = pd.Series(reg.coef_, index=features)

plt.figure(figsize=(6, 4))
coefs.sort_values().plot(kind='barh', color='skyblue')
plt.title("图表7：多元线性回归标准化系数")
plt.xlabel("回归系数")
plt.tight_layout()
os.makedirs("figures", exist_ok=True)
plt.savefig("figures/图表7_线性回归系数.png", dpi=300)
plt.close()

# ========== 图表8：随机森林特征重要性 ==========
rf = RandomForestRegressor(random_state=0)
rf.fit(X, y)
importances = pd.Series(rf.feature_importances_, index=features)

plt.figure(figsize=(6, 4))
importances.sort_values().plot(kind='barh', color='salmon')
plt.title("图表8：随机森林特征重要性评分")
plt.xlabel("重要性得分")
plt.tight_layout()
plt.savefig("figures/图表8_随机森林特征重要性.png", dpi=300)
plt.close()

# ========== 图表9：各城市的主导因素对比 ==========
city_results = {}
for city in df_scaled["City"].unique():
    sub = df_scaled[df_scaled["City"] == city]
    reg_city = LinearRegression().fit(sub[features], sub["UHI"])
    city_results[city] = pd.Series(reg_city.coef_, index=features)

city_df = pd.DataFrame(city_results).T

city_df.plot(kind="bar", figsize=(9, 6), colormap="tab10")
plt.title("图表9：不同城市的主导因素回归系数对比")
plt.ylabel("标准化回归系数")
plt.axhline(0, color='black', linestyle='--', linewidth=1)
plt.tight_layout()
plt.savefig("figures/图表9_不同城市主导因素对比.png", dpi=300)
plt.close()

# ========== 图表10：季节性热岛强度分析 ==========
plt.figure(figsize=(8, 6))
sns.boxplot(data=df_season, x="Season", y="UHI", hue="City")
plt.title("图表10：不同季节三城市热岛强度分布")
plt.ylabel("热岛强度（℃）")
plt.xlabel("季节")
plt.grid(True, linestyle='--', alpha=0.3)
plt.tight_layout()
plt.savefig("figures/图表10_季节性热岛强度对比.png", dpi=300)
plt.close()

print("✅ 所有分析图表已生成，保存在 figures 文件夹中。")
