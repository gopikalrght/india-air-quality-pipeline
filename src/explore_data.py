import pandas as pd
from pathlib import Path
df=pd.read_csv('data/raw/cpcb_dly_aq_west_bengal-2015.csv')
df=df.rename(columns={
    'Stn Code':'station_code',
    'Sampling Date': 'sampling_date',
    'State':'state',
    'City/Town/Village/Area':'city',
    'Location of Monitoring Station':'station_location',
    'Agency':'agency',
    'Type of Location':'location_type',
    'SO2':'so2',
    'NO2':'no2',
    'RSPM/PM10':'pm10',
    'PM 2.5':'pm25'
                      })

text_columns = [
    "state",
    "city",
    "station_location",
    "agency",
    "location_type"
]

for column in text_columns:
    df[column] = df[column].str.strip()
    df[column] = df[column].replace("", pd.NA)
df["sampling_date"]=pd.to_datetime(
    df["sampling_date"],
    format="%d-%m-%y",
    errors="coerce"
)
l=["so2","no2","pm10","pm25"]
for i in l:
    df[i]=pd.to_numeric(df[i],errors="coerce")
'''duplicate_count = df.duplicated().sum()
for i in l:
    print(i, (df[i] < 0).sum())'''
required_columns = [
    "sampling_date",
    "state",
    "city",
    "station_location"
]

#print(df[required_columns].isnull().sum())
output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

df.to_csv(output_dir / "air_quality_cleaned.csv", index=False)
# Read the cleaned CSV again
check_df = pd.read_csv(
    output_dir / "air_quality_cleaned.csv",
    parse_dates=["sampling_date"]
)

print("\nFINAL VALIDATION")

print("Original cleaned shape:", df.shape)
print("Saved file shape:", check_df.shape)

print("\nColumn names:")
print(check_df.columns.tolist())

print("\nMissing values:")
print(check_df.isnull().sum())

print("\nDuplicate records:")
print(check_df.duplicated().sum())

print("\nData types:")
print(check_df.dtypes)