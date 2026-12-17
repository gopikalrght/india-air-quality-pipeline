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