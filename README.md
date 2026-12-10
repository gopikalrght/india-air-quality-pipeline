# India Air Quality Data Pipeline

An end-to-end beginner data engineering project that ingests Indian air-quality data, cleans and validates it using Python, stores it in SQLite, and answers analytical questions using SQL.

## Objective

Build a simple, reproducible data pipeline to demonstrate:
- Data ingestion
- Data cleaning
- Data validation
- Database design
- SQL analysis
- Git/GitHub workflow

## Planned Pipeline

Raw CSV data → Python/Pandas cleaning → Data-quality checks → SQLite database → SQL analysis

## Skills Demonstrated

- Python
- Pandas
- SQL
- SQLite
- Data cleaning
- Data-quality validation
- Git/GitHub
- Documentation

## Planned SQL Questions

1. Which locations have the highest average PM2.5?
2. Which dates have the highest average PM2.5?
3. How does average PM2.5 change month-wise?
4. Which pollutants have the highest average concentrations?
5. Which locations have frequent missing pollutant readings?
6. Which dates recorded the highest pollutant concentrations?
7. How do pollutant levels vary across monitoring locations?

## SQL Analysis

1. Top 10 locations by average PM2.5
2. Date with the highest average PM2.5
3. Station with the highest average PM2.5

These queries help identify locations and dates with high average PM2.5 concentrations in the dataset.

### Monthly PM2.5 Trend

The month with the highest average PM2.5 was identified using
GROUP BY on the month extracted from the sampling date.

This analysis helps understand seasonal pollution patterns.


### Yearly PM2.5 Trend

The average PM2.5 concentration for each year was calculated by extracting the year from the sampling date and grouping the records using `GROUP BY`.

This analysis helps compare average PM2.5 concentrations across different years and identify the year with the highest average concentration.