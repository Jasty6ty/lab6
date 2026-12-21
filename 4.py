import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns

np.random.seed(42)
n = 50

df = pd.DataFrame({
    'date': pd.date_range(start='2026-01-01', periods=n, freq='D'),
    'revenue': np.round(np.random.uniform(1000, 15000, size=n), 2),
    'users': np.random.randint(50, 1000, size=n),
    'conversion': np.round(np.random.uniform(0.01, 0.15, size=n), 4),
    'channel': np.random.choice(['organic', 'ads', 'email', 'social'], size=n),
    'region': np.random.choice(['North', 'South', 'East', 'West'], size=n)
})

print(df.head())
print("\nИнформация:")
print(df.info())

df_d = df.sort_values('date').groupby('date', as_index=False).agg({
    'revenue': 'sum',
    'users': 'sum',
    'conversion': 'mean',
})

sns.set_theme(style='whitegrid', palette='Set2')


fig, ax = plt.subplots(figsize=(10, 5))
sns.histplot(
    data=df,
    x='conversion',
    hue='channel',
    kde=True,
    bins=15,
    alpha=0.35,
    element='step',
    ax=ax,
)
ax.set_title('Распределение conversion по каналам')
ax.set_xlabel('Conversion')
ax.set_ylabel('Количество / плотность')
plt.tight_layout()
plt.show()

fig, ax = plt.subplots(figsize=(12, 6))
sns.boxplot(
    data=df,
    x='region',
    y='revenue',
    hue='channel',
    ax=ax,
)
ax.set_title('Выручка (revenue) по регионам и каналам')
ax.set_xlabel('Регион')
ax.set_ylabel('Revenue')
ax.legend(title='Channel', bbox_to_anchor=(1.02, 1), loc='upper left')
plt.tight_layout()
plt.show()

fig, ax = plt.subplots(figsize=(10, 5))
sns.violinplot(
    data=df,
    x='region',
    y='conversion',
    inner='quartile',
    cut=0,
    ax=ax,
)
ax.set_title('Распределение conversion по регионам')
ax.set_xlabel('Регион')
ax.set_ylabel('Conversion')
plt.tight_layout()
plt.show()