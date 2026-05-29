import pandas as pd

def pickup_zone_summary(trips):

    summary = (
        trips.groupby(
            ["pickup_borough", "pickup_zone"]
        )
        .agg(
            trip_count=("total_amount", "count"),
            total_revenue=("total_amount", "sum"),
            avg_revenue=("total_amount", "mean"),
            avg_distance=("trip_distance", "mean"),
            min_distance=("trip_distance", "min"),
            max_distance=("trip_distance", "max")
        )
        .reset_index()
    )

    summary.to_csv(
        "./data/cleaned/pickup_zone_summary.csv",
        index=False
    )

    return summary


def payment_month_summary(trips):
    summary =(
        trips.groupby(["pickup_month", "payment_type"]).agg(
            trip_count = ("total_amount", "count"),
            total_revenue = ("total_amount", "sum"),
            average_fare=("fare_amount", "mean"),
            min_fare = ("fare_amount", "min"),
            max_fare = ("fare_amount", "max")
        ).reset_index()
    )
    
    summary.to_csv("./data/cleaned/payment_month_summary.csv", index=False)
    
    return summary


def borough_hour_pivot(trips):

    pivot_df = trips.pivot_table(
        index="pickup_hour",
        columns="pickup_borough",
        values="total_amount",
        aggfunc="sum",
        fill_value=0
    )

    pivot_df.to_csv(
        "./data/cleaned/borough_hour_pivot.csv",index = False
    )

    return pivot_df


def borough_hour_long(pivot_df):
    pivot_df = pivot_df.reset_index()
    
    long_df = pivot_df.melt(
        id_vars = "pickup_hour",
        var_name = "pickup_borough",
        value_name = "revenue"
    )
    
    long_df.to_csv("./data/cleaned/borough_hour_long.csv", index= False)
    
    return long_df


def join_quality_report(quality_metrics):

    report_df = pd.DataFrame(
        list(quality_metrics.items()),
        columns=["metric", "value"]
    )

    report_df.to_csv(
        "./data/cleaned/join_quality_report.csv",
        index=False
    )

    return report_df