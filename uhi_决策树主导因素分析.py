# -*- coding:utf-8 -*-
"""
脚本名称：uhi_决策树主导因素分析.py
功能：使用决策树回归模型判断哪个社会经济变量对热岛效应影响最大
"""

import pandas as pd
from sklearn.tree import DecisionTreeRegressor, plot_tree
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import os

# 设置中文显示（需要系统支持 SimHei 字体）
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False

# ========== 读取数据文件 ==========
uhi_file = "热岛强度_年均.csv"
socio_file = "三城市_世界银行API爬取数据_2005_2023.csv"

df_uhi = pd.read_csv(uhi_file)
df_socio = pd.read_csv(socio_file)
df = pd.merge(df_uhi, df_socio, on=["City", "Year"])

# 清理多余列
if "UHI_x" in df.columns:
    df = df.rename(columns={"UHI_x": "UHI"}).drop(columns=["UHI_y"])

# ========== 特征标准化处理 ==========
features = ["Population", "GDP_USD", "UrbanizationRate"]
X = df[features]
y = df["UHI"]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ========== 训练决策树回归器 ==========
tree = DecisionTreeRegressor(max_depth=3, random_state=42)
tree.fit(X_scaled, y)

# ========== 图表11：可视化决策树结构 ==========
os.makedirs("figures", exist_ok=True)
plt.figure(figsize=(10, 6))
plot_tree(tree, feature_names=features, filled=True, rounded=True)
plt.title("图表11：基于决策树的主导因素判断")
plt.tight_layout()
plt.savefig("figures/图表11_决策树主导因素判断.png", dpi=300)
plt.close()

print("✅ 决策树建模与图表输出完成，图表保存在 figures 文件夹中。")
