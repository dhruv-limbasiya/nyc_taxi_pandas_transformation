# NYC Taxi Analytics Pipeline

## Project Overview

This project analyzes NYC Taxi trip data using Pandas. The pipeline loads monthly taxi trip records, cleans invalid trips, creates time-based features, enriches trip records with pickup and dropoff zone information, and generates analytical reports.

## Dataset

Source: NYC Taxi and Limousine Commission (TLC)

Files Used:

* yellow_tripdata_2024-01.parquet
* yellow_tripdata_2024-02.parquet
* taxi_zone_lookup.csv

## Project Structure

src/

* extract.py
* transform.py
* report.py
* main.py

data/raw/

* yellow_tripdata_2024-01.parquet
* yellow_tripdata_2024-02.parquet
* taxi_zone_lookup.csv

data/cleaned/

* pickup_zone_summary.csv
* payment_month_summary.csv
* borough_hour_pivot.csv
* borough_hour_long.csv
* join_quality_report.csv

## Pipeline Steps

1. Load January and February taxi trip data.
2. Concatenate monthly datasets.
3. Create:

   * trip_minutes
   * pickup_month
   * pickup_date
   * pickup_hour
4. Remove invalid trips:

   * total_amount <= 0
   * trip_distance <= 0
   * trip_minutes <= 0
5. Join pickup zone information.
6. Join dropoff zone information.
7. Generate aggregation reports.
8. Create pivot and long-format reports.
9. Generate join quality report.

## Generated Outputs

### pickup_zone_summary.csv

Revenue and trip metrics by pickup borough and pickup zone.

### payment_month_summary.csv

Revenue and fare analysis grouped by month and payment type.

### borough_hour_pivot.csv

Hourly revenue report by pickup borough.

### borough_hour_long.csv

Dashboard-ready long format version of the pivot report.

### join_quality_report.csv

Data quality metrics including row counts and unmatched joins.

## Business Insights

### Insight 1: Highest Revenue Pickup Zone

* Zone: JFK Airport
* Total Revenue: 21047908.97
* Evidence: pickup_zone_summary.csv

### Insight 2: Busiest Pickup Borough

* Borough: Manhattan
* Trip Count:  5,204,816
* Evidence: pickup_zone_summary.csv

### Insight 3: Peak Revenue Hour in Manhattan

* Hour: 18
* Revenue: 8,999,362.18
* Evidence: borough_hour_pivot.csv

## Technologies Used

* Python
* Pandas
* Parquet
* CSV
* Data Aggregation
* Data Transformation
* Data Quality Validation

## How to Run

```bash
python main.py
```

Running the pipeline generates all required analytical reports inside the data/cleaned directory.
