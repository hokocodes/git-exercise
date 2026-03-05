import pandas as pd
import logging
logging.basicConfig(level=logging.INFO) # Set the minimum level to INFO
logging.info("Starting data cleaning process...")

df = pd.read_csv('data/sales_data.csv')
logging.info(f"Initial data loaded: {df.shape[0]} rows and {df.shape[1]} columns")
df['sales_amount'] = pd.to_numeric(df['sales_amount'], errors='coerce')

logging.info("Converting sales amounts to numeric...")
df = df.dropna(subset=['sales_amount'])
df['tax'] = df['sales_amount'] * 0.0825
logging.info("Calculating tax amounts...")
df.to_csv('data/clean_sales_data.csv', index=False)
logging.info("Data cleaning completed successfully.")
