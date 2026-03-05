import pandas as pd

df = pd.read_csv('data/clean_sales_data.csv')
region = df.groupby('region')['sales_amount'].sum().reset_index()
total_avg = df['sales_amount'].mean()
print(total_avg)

summary = df.describe()
print(summary)

summary.to_csv('data/sales_summary.csv', index=False)