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
missing=df["pm25"].isnull().sum()
print(missing)
total_records = len(df)
missing_percentage = (missing / total_records) * 100

print("Total records:", total_records)
print("Missing percentage:", missing_percentage)
df["city_clean"] = df["city"].str.strip().str.title()

city_count = df.groupby("city_clean")["pm25"].apply(
    lambda x: x.isnull().sum()
)

print(city_count)
df["sampling_date"] = pd.to_datetime(df["sampling_date"])
df["month"] = df["sampling_date"].dt.month
month_count = df.groupby("month")["pm25"].apply(
    lambda x: x.isnull().sum()
)

city_summary= df.groupby("city_clean").agg(
    total_records=("pm25","size"),
    missing_pm25=("pm25",lambda x:x.isna().sum()),
    available_pm25=("pm25","count")
)

print(month_count)
print(city_summary)

mean_pm25=df.groupby("city_clean")["pm25"].mean().dropna()
print(mean_pm25)

monthly_available = (
    df.groupby(["city_clean", "month"])["pm25"]
    .count()
    .unstack(fill_value=0)
)
print(monthly_available.to_string())
print(monthly_available)

four_cities = ["Barrackpore", "Durgapur", "Howrah", "Kolkata"]

filtered_df = df[df["city_clean"].isin(four_cities)]

print(filtered_df["city_clean"].unique())

common_month_avg = filtered_df.groupby("city_clean")["pm25"].mean()

print(common_month_avg)