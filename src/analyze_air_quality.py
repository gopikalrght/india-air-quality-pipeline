import pandas as pd
import sqlite3
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_FILE = PROJECT_DIR / "database" / "air_quality.db"
connection = sqlite3.connect(DB_FILE)

query = PROJECT_DIR / "sql" / "pm25_category_summary.sql"

with open(query, "r") as file:
    sql_query = file.read()

result = connection.execute(sql_query)

for row in result:
    print(row)

connection.close()

df=pd.read_csv("data/processed/air_quality_cleaned.csv")

print(df["pm25"].mean(),df["pm25"].median())
q1=df["pm25"].quantile(0.25)
q3=df["pm25"].quantile(0.75)
iqr=q3-q1  #difference between q3 q1
lower_limit = q1 - 1.5 * iqr
lower_outliers=(df["pm25"] < lower_limit).sum()
upper_limit = q3 + 1.5 * iqr
upper_outliers=(df["pm25"] > upper_limit).sum()
total_outliers=lower_outliers+upper_outliers
print(q1,q3,iqr,lower_limit,upper_limit,total_outliers)
