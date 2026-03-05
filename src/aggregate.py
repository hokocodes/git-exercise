import pandas as pd
import logging

logging.basicConfig(level=logging.INFO) # Set the minimum level to INFO
logging.info("Starting data aggregation...")

df = pd.read_csv('data/clean_sales_data.csv')
region = df.groupby('region')['sales_amount'].sum().reset_index()
total_avg = df['sales_amount'].mean()
logging.info(f"Total average sales amount: {total_avg}")

summary = df.describe()
logging.info("Generating sales summary...")
logging.info(f"Sales summary generated: {summary.shape[0]} rows")
print(summary)

summary.to_csv('data/sales_summary.csv', index=False)