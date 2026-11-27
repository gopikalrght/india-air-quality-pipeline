import pandas as pd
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
print(df.columns)