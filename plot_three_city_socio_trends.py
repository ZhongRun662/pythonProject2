# -*- coding:utf-8 -*-
"""
脚本名称：plot_three_city_socio_trends.py
功能：根据世界银行爬取的三城市数据，绘制三张图表（人口、GDP、城市化率）
输入：三城市_世界银行API爬取数据_2005_2023.csv
输出：图表1~3 PNG 图像
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 中文字体设置（可按需修改）
plt.rcParams['font.family'] = 'SimHei'  # 使用黑体，防止中文乱码
plt.rcParams['axes.unicode_minus'] = False

# 读取数据
df = pd.read_csv("三城市_世界银行API爬取数据_2005_2023.csv")

# 图表1：人口趋势图
plt.figure(figsize=(10, 6))
sns.lineplot(data=df, x="Year", y="Population", hue="City", marker="o")
plt.title("图表1：2005–2023 年三城市人口变化趋势")
plt.ylabel("人口（人）")
plt.xlabel("年份")
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig("图表1_人口趋势.png", dpi=300)
plt.close()

# 图表2：GDP趋势图
plt.figure(figsize=(10, 6))
sns.lineplot(data=df, x="Year", y="GDP_USD", hue="City", marker="o")
plt.title("图表2：2005–2023 年三城市 GDP 变化趋势")
plt.ylabel("GDP（美元）")
plt.xlabel("年份")
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig("图表2_GDP趋势.png", dpi=300)
plt.close()

# 图表3：城市化率趋势图
plt.figure(figsize=(10, 6))
sns.lineplot(data=df, x="Year", y="UrbanizationRate", hue="City", marker="o")
plt.title("图表3：2005–2023 年三城市城市化率变化趋势")
plt.ylabel("城市化率（%）")
plt.xlabel("年份")
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig("图表3_城市化率趋势.png", dpi=300)
plt.close()

print("✅ 图表1~3 绘制完成，已保存为 PNG 文件。")
