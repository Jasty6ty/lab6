import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import seaborn as sns

np.random.seed(42)
n = 50

df = pd.DataFrame({
    'date': pd.date_range(start='2026-01-01', periods=n, freq='D'),
    'revenue': np.round(np.random.uniform(1000, 15000, size=n), 2),
    'users': np.random.randint(50, 1000, size=n),
    'conversion': np.round(np.random.uniform(0.01, 0.15, size=n), 4),
    'channel': np.random.choice(['organic', 'ads', 'email', 'social'], size=n),
    'region': np.random.choice(['North', 'South', 'East', 'West'], size=n),
})

print(df.head())
print('\nИнформация:')
print(df.info())

df_d = df.sort_values('date').groupby('date', as_index=False).agg({
    'revenue': 'sum',
    'users': 'sum',
    'conversion': 'mean',
})

df_plot = df.copy()
df_plot['date'] = pd.to_datetime(df_plot['date'])
df_plot['week'] = (
    df_plot['date']
    .dt.to_period('W')
    .apply(lambda r: r.start_time.strftime('%Y-%m-%d'))
)
df_plot = df_plot.sort_values('date')

df_ch_daily = df_plot.groupby(['date', 'channel'], as_index=False).agg({
    'revenue': 'sum',
    'users': 'sum',
    'conversion': 'mean',
})
fig_line = px.line(
    df_ch_daily,
    x='date',
    y='revenue',
    color='channel',
    markers=True,
    hover_data={'users': True, 'conversion': ':.4f', 'date': '|%Y-%m-%d'},
    title='Динамика выручки по каналам',
)
fig_line.update_layout(xaxis_title='Дата', yaxis_title='Выручка (revenue)')
fig_line.show()

fig_scatter = px.scatter(
    df_plot,
    x='users',
    y='revenue',
    size='users',
    color='region',
    hover_name='channel',
    hover_data={'date': '|%Y-%m-%d', 'conversion': ':.4f'},
    size_max=35,
    title='Users vs Revenue (размер — users, цвет — region)',
)
fig_scatter.update_layout(
    xaxis_title='Пользователи (users)', yaxis_title='Выручка (revenue)'
)
fig_scatter.show()


df_weekly = (
    df_plot.groupby(['week', 'channel'], as_index=False)
    .agg({'users': 'sum', 'revenue': 'sum', 'conversion': 'mean'})
    .sort_values('week')
)
fig_anim = px.scatter(
    df_weekly,
    x='users',
    y='revenue',
    size='users',
    color='channel',
    animation_frame='week',
    animation_group='channel',
    hover_data={'conversion': ':.4f'},
    range_x=[0, df_weekly['users'].max() * 1.15],
    range_y=[0, df_weekly['revenue'].max() * 1.15],
    title='Анимация по неделям: Users vs Revenue',
)
fig_anim.update_layout(
    xaxis_title='Пользователи (users)', yaxis_title='Выручка (revenue)'
)
fig_anim.show()

fig_anim.write_html(
    'plotly_animated_scatter.html', include_plotlyjs=True, full_html=True
)