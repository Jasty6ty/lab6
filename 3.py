import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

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


#Шрифт с поддержкой кириллицы
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Liberation Sans']
plt.rcParams['axes.unicode_minus'] = False

#cтиль seaborn-v0_8-whitegrid
try:
    plt.style.use('seaborn-v0_8-whitegrid')
except OSError:
    plt.style.use('seaborn-whitegrid')

fig, ax1 = plt.subplots(figsize=(11, 5))


color_rev = '#1f77b4'
line1, = ax1.plot(
    df_d['date'],
    df_d['revenue'],
    color=color_rev,
    marker='o',
    markersize=3,
    linewidth=1.8,
    label='Выручка (revenue)',
)
ax1.set_xlabel('Дата')
ax1.set_ylabel('Выручка (revenue)', color=color_rev)
ax1.tick_params(axis='y', labelcolor=color_rev)


ax2 = ax1.twinx()
color_users = '#d95f02'
line2, = ax2.plot(
    df_d['date'],
    df_d['users'],
    color=color_users,
    linestyle='--',
    linewidth=1.5,
    label='Пользователи (users)',
)
ax2.set_ylabel('Пользователи (users)', color=color_users)
ax2.tick_params(axis='y', labelcolor=color_users)
ax2.grid(False)

max_idx = df_d['revenue'].idxmax()
max_date = df_d.loc[max_idx, 'date']
max_rev = df_d.loc[max_idx, 'revenue']

ax1.scatter([max_date], [max_rev], color='#b22222', zorder=5)
ax1.annotate(
    f'Макс. выручка: {max_rev:,.2f}',
    xy=(max_date, max_rev),
    xytext=(0, 22),
    textcoords='offset points',
    ha='center',
    fontsize=9,
    fontweight='bold',
    color='#b22222',
    bbox=dict(boxstyle='round,pad=0.3', facecolor='#fff5f5', edgecolor='#b22222', alpha=0.95),
    arrowprops=dict(arrowstyle='->', color='#b22222', lw=1.5),
)

lines = [line1, line2]
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc='upper left')

ax1.set_title('Динамика выручки и пользователей по дням')
fig.autofmt_xdate()
plt.tight_layout()

fig.savefig('task3.png', dpi=150, bbox_inches='tight')
fig.savefig('task3.svg', dpi=150, bbox_inches='tight')

plt.show()