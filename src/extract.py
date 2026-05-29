import pandas as pd

def extract(jan_path, feb_path, zone_path):
    trip_cols = ["tpep_pickup_datetime", "tpep_dropoff_datetime", "PULocationID",
             "DOLocationID", "passenger_count", "trip_distance",
             "fare_amount", "total_amount", "payment_type"]
    
    jan = pd.read_parquet(jan_path, columns=trip_cols)
    feb = pd.read_parquet(feb_path, columns=trip_cols)
    zones = pd.read_csv(zone_path)
    trips = pd.concat([jan, feb], ignore_index=True)
    
    return trips, zones 