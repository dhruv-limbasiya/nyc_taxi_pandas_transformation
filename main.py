from src.extract import extract
from src.transform import transform
from src.report import pickup_zone_summary
from src.report import payment_month_summary
from src.report import borough_hour_pivot
from src.report import join_quality_report
from src.report import borough_hour_long

trips, zones = extract("./data/raw/yellow_tripdata_2024-01 (1).parquet","./data/raw/yellow_tripdata_2024-02.parquet","./data/raw/taxi_zone_lookup.csv")

trips, quality_metrics = transform(trips, zones)

pickup_zone_summary = pickup_zone_summary(trips)

payment_month_summary = payment_month_summary(trips)

borough_hour_pivot = borough_hour_pivot(trips)

join_quality_report(quality_metrics)

borough_hour_long = borough_hour_long(borough_hour_pivot)
