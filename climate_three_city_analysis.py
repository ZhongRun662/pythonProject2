import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
import numpy as np

# 设置中文显示（如不支持可使用英文字体）
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


# === 1. 加载三个城市数据（请替换为你本地文件路径） ===
df1 = pd.read_csv("data/processed/ben_gurion.csv", parse_dates=["DATE"])
df2 = pd.read_csv("data/processed/bhumibol_dam.csv", parse_dates=["DATE"])
df3 = pd.read_csv("data/processed/buenos_aires.csv", parse_dates=["DATE"])

# === 2. 添加城市列并合并 ===
df1["城市"] = "Ben Gurion"
df2["城市"] = "Bhumibol Dam"
df3["城市"] = "Buenos Aires"
df_all = pd.concat([df1, df2, df3], ignore_index=True)

# === 3. 添加年月/季节列 ===
df_all["年份"] = df_all["DATE"].dt.year
df_all["月份"] = df_all["DATE"].dt.month
df_all["季节"] = df_all["月份"].map({12:"冬", 1:"冬", 2:"冬",
                                     3:"春", 4:"春", 5:"春",
                                     6:"夏", 7:"夏", 8:"夏",
                                     9:"秋",10:"秋",11:"秋"})

# === 图表 1：年均气温趋势 ===
annual = df_all.groupby(["年份", "城市"])["TEMP_C"].mean().reset_index()

plt.figure(figsize=(10, 6))
for city in annual["城市"].unique():
    subset = annual[annual["城市"] == city]
    plt.plot(subset["年份"], subset["TEMP_C"], marker='o', label=city)
plt.title("图表 1：2005–2023 年三城市年均气温趋势")
plt.xlabel("年份")
plt.ylabel("年均气温（°C）")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig("图表1_年均气温趋势.png", dpi=300)
plt.show()

# === 图表 2：季节气温箱线图（波动对比）===
plt.figure(figsize=(12, 6))
sns.boxplot(data=df_all, x="季节", y="TEMP_C", hue="城市")
plt.title("图表 2：2005–2023 年三城市季节气温箱线图")
plt.xlabel("季节")
plt.ylabel("气温（°C）")
plt.legend(title="城市")
plt.grid(True, axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.savefig("图表2_季节气温箱线图.png", dpi=300)
plt.show()

# === 图表 3：年均温趋势线拟合 + R² ===
plt.figure(figsize=(10, 6))
for city in annual["城市"].unique():
    subset = annual[annual["城市"] == city]
    X = subset["年份"].values.reshape(-1, 1)
    y = subset["TEMP_C"].values
    model = LinearRegression().fit(X, y)
    y_pred = model.predict(X)
    r2 = model.score(X, y)
    plt.plot(subset["年份"], y, 'o-', label=f"{city} 实际")
    plt.plot(subset["年份"], y_pred, '--', label=f"{city} 拟合 (R²={r2:.3f})")

plt.title("图表 3：年均气温回归拟合（含趋势线与 R²）")
plt.xlabel("年份")
plt.ylabel("年均气温（°C）")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig("图表3_年均气温拟合趋势.png", dpi=300)
plt.show()
