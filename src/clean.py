import pandas as pd

df = pd.read_csv('data/sales_data.csv')
df['sales_amount'] = pd.to_numeric(df['sales_amount'], errors='coerce')
df = df.dropna(subset=['sales_amount'])
df['tax'] = df['sales_amount'] * 0.0825
df.to_csv('data/clean_sales_data.csv', index=False)
