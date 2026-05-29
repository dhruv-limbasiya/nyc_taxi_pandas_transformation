import pandas as pd

def transform(trips, zones):
    
    raw_rows = len(trips)
    trips["trip_minutes"] = (trips["tpep_dropoff_datetime"] - trips["tpep_pickup_datetime"]).dt.total_seconds() / 60
    
    trips = trips[
        (trips["total_amount"] > 0) &
        (trips["trip_distance"] > 0) &
        (trips["trip_minutes"] > 0)
    ]    
    
    cleaned_rows = len(trips)
        
    trips["pickup_month"] = trips["tpep_pickup_datetime"].dt.month

    trips["pickup_date"] = trips["tpep_pickup_datetime"].dt.date

    trips["pickup_hour"] = trips["tpep_pickup_datetime"].dt.hour
    
    pickup_zones = zones.rename(
        columns={
            "LocationID": "PULocationID",
            "Borough": "pickup_borough",
            "Zone": "pickup_zone"
        }
    )

    trips = pd.merge(
        trips,
        pickup_zones[["PULocationID", "pickup_borough", "pickup_zone"]],
        on="PULocationID",
        how="left"
    )
    
    unmatched_pickup_zones = trips["pickup_borough"].isna().sum()

    # Dropoff join
    dropoff_zones = zones.rename(
        columns={
            "LocationID": "DOLocationID",
            "Borough": "dropoff_borough",
            "Zone": "dropoff_zone"
        }
    )

    trips = pd.merge(
        trips,
        dropoff_zones[["DOLocationID", "dropoff_borough", "dropoff_zone"]],
        on="DOLocationID",
        how="left"
    )
    
    unmatched_dropoff_zones = trips["dropoff_borough"].isna().sum()
    
    final_rows = len(trips)

    quality_metrics = {
        "raw_rows": raw_rows,
        "cleaned_rows": cleaned_rows,
        "unmatched_pickup_zones": unmatched_pickup_zones,
        "unmatched_dropoff_zones": unmatched_dropoff_zones,
        "final_rows": final_rows
    }

    return trips,quality_metrics