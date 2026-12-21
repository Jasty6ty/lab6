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

#revenue
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(df_d['date'], df_d['revenue'], marker='o', markersize=3, linewidth=1.5)
ax.set_title('Revenue')
ax.set_xlabel('Date')
ax.set_ylabel('Revenue')
ax.grid(True, alpha=0.3)
fig.autofmt_xdate()
plt.tight_layout()
plt.show()

#conversion
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(df['conversion'], bins=20, edgecolor='black', alpha=0.75)
ax.set_title('Conversion')
ax.set_xlabel('Conversion')
ax.set_ylabel('Frequency')
ax.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.show()

#scatter users vs revenue
fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(df['users'], df['revenue'], alpha=0.7, edgecolors='none')
ax.set_title('Users vs Revenue')
ax.set_xlabel('Users')
ax.set_ylabel('Revenue')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


fig, axes = plt.subplots(2, 2, figsize=(14, 9))

axes[0, 0].plot(df_d['date'], df_d['revenue'], linewidth=1.5)
axes[0, 0].set_title('Revenue')
axes[0, 0].set_xlabel('Date')
axes[0, 0].set_ylabel('Revenue')
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].tick_params(axis='x', rotation=30)

axes[0, 1].hist(df['conversion'], bins=20, edgecolor='black', alpha=0.75)
axes[0, 1].set_title('Conversion')
axes[0, 1].set_xlabel('Conversion')
axes[0, 1].set_ylabel('Frequency')
axes[0, 1].grid(True, axis='y', alpha=0.3)

gs = axes[1, 0].get_gridspec()
axes[1, 0].remove()
axes[1, 1].remove()
ax_scatter = fig.add_subplot(gs[1, :])

ax_scatter.scatter(df['users'], df['revenue'], alpha=0.7)
ax_scatter.set_title('Users vs Revenue')
ax_scatter.set_xlabel('Users')
ax_scatter.set_ylabel('Revenue')
ax_scatter.grid(True, alpha=0.3)

fig.suptitle('Overview Metrics', fontsize=14)
plt.tight_layout()
plt.show()

