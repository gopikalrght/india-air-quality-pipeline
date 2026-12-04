import pandas as pd
import sqlite3
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = PROJECT_DIR / "data" / "processed" / "air_quality_cleaned.csv"
DB_DIR = PROJECT_DIR / "database"
DB_DIR.mkdir(parents=True, exist_ok=True)
DB_FILE=DB_DIR/"air_quality.db"
df = pd.read_csv(CSV_FILE)
connection = sqlite3.connect(DB_FILE)
df.to_sql("air_quality", connection, if_exists="replace", index=False)
cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM air_quality;")
count = cursor.fetchone()[0]

print("Rows loaded:", count)

connection.close()