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

### Seasonal PM2.5 Analysis

The seasonal analysis shows that Winter recorded the highest average PM2.5 concentration at 91.11, followed by Post-Monsoon at 83.70 and Summer at 64.00. Monsoon recorded the lowest average at 40.56.

Higher winter pollution may be associated with weaker atmospheric mixing and the accumulation of emissions from traffic and industries. During the monsoon, rainfall can help remove airborne particles, contributing to lower PM2.5 concentrations.

These observations are based on the available 2015 dataset and do not establish weather as the sole cause of seasonal differences.

### Dataset Limitation

The dataset contains records only from the year 2015. Therefore, year-wise comparison is limited because data from only one year is available. However, monthly and seasonal analysis is still possible within the available year. Using a multi-year dataset in the future would help identify long-term pollution trends and compare changes across different years.

### PM2.5 Category Classification and Mean-Median Analysis

Classified PM2.5 readings into five categories: Good, Moderate, Poor, Very Poor and Severe using SQL `CASE WHEN`. Counted the records in each category and sorted them from highest to lowest frequency.

Loaded the cleaned CSV using Pandas and calculated the mean and median of the PM2.5 column.

- Mean PM2.5: 64.89
- Median PM2.5: 62.00

The mean PM2.5 value (64.89) is higher than the median (62.00), suggesting that higher PM2.5 readings may be pulling the average upward. This may indicate a positively skewed distribution.

### PM2.5 Outlier Analysis Using the IQR Method

The IQR method was used to identify outliers in the PM2.5 column.

- Q1: 39.0
- Q3: 86.0
- IQR: 47.0
- Lower limit: -31.5
- Upper limit: 156.5
- Total outliers: 7

All seven outliers were above the upper limit of 156.5, indicating unusually high PM2.5 readings.

This supports the earlier observation that the mean (64.89) is higher than the median (62.00). These higher readings may pull the mean upward, suggesting a positively skewed distribution.

### Missing Data Analysis

The cleaned dataset contains 2,497 records, of which 1,857 PM2.5 values (74.37%) are missing. Only 640 records (25.63%) contain available PM2.5 measurements.

The city-wise analysis shows that Kolkata has the highest number of missing readings (714). Barrackpore, Durgapur and Howrah have no missing PM2.5 values.

Missing readings occur in all 12 months, with monthly counts ranging from 126 to 178.

**Handling of Missing Values:**

Missing PM2.5 values were preserved as NULL/NaN rather than being removed or replaced with estimated values. This maintains the original records without introducing artificial measurements.

**Impact on Statistical Analysis:**

Pandas excludes missing values when calculating the mean, median, quartiles and IQR. Therefore, the previously calculated mean (64.89), median (62.00) and IQR (47.00) are based on the 640 available PM2.5 readings, not all 2,497 records.

Since 74.37% of the PM2.5 readings are missing, these statistics may not fully represent the entire dataset. The uneven distribution of missing values across cities and months may also introduce bias into comparisons.

### Missing PM2.5 Values and City-wise Average Analysis

A total of 1,857 out of 2,497 PM2.5 readings (74.37%) are missing. Only 640 readings are available, and all of them come from four cities: Barrackpore, Durgapur, Howrah, and Kolkata. The remaining nine cities have no available PM2.5 readings.

The average PM2.5 values were calculated using the available readings for each city. Since most cities have no available data, these averages may not represent PM2.5 conditions across all cities in West Bengal. The missing data limits the representativeness of the analysis.

### Comparison Using Common Months

All four cities have available PM2.5 readings in all 12 months of 2015.

- The comparison uses January–December 2015, ensuring that all four cities are compared over the same months.
- The city-wise average PM2.5 values remain unchanged.
- The ranking also remains unchanged: Barrackpore, Howrah, Durgapur, and Kolkata.

Since all four cities have readings across the same 12 months, no months needed to be excluded from the comparison.