import pandas as pd
from pathlib import Path

# STEP 1: Load monthly dataset

file_path = Path("data/processed/monthly_aqi_timeseries.csv")

df = pd.read_csv(file_path)

df["Month"] = pd.to_datetime(df["Month"])

cities = ["Delhi", "Mumbai", "Kolkata", "Bengaluru"]

print("=" * 60)
print("MONTHLY AQI DATA QUALITY VERIFICATION")
print("=" * 60)

print("\nDataset shape:", df.shape)


# STEP 2: Verify city-wise monthly coverage

print("\nCITY-WISE MONTHLY COVERAGE")

for city in cities:

    city_df = df[df["City Cleaned"] == city].copy()

    start = city_df["Month"].min()
    end = city_df["Month"].max()

    expected_months = len(
        pd.date_range(start=start, end=end, freq="MS")
    )

    actual_months = len(city_df)

    print(f"\nCity: {city}")
    print("Start month:", start.date())
    print("End month:", end.date())
    print("Expected months:", expected_months)
    print("Actual months:", actual_months)
    print("Missing calendar months:", expected_months - actual_months)


# STEP 3: Check missing AQI values

print("\n\nMISSING AQI VALUES")

missing_aqi = df[df["AQI_Mean"].isna()]

print("Total missing AQI months:", len(missing_aqi))

if len(missing_aqi) > 0:
    print("\nMissing AQI month details:")
    print(
        missing_aqi[
            ["Month", "City Cleaned", "Observation_Count"]
        ].to_string(index=False)
    )


# STEP 4: Check zero observation months

print("\n\nZERO OBSERVATION MONTHS")

zero_observations = df[df["Observation_Count"] == 0]

print("Total zero observation months:", len(zero_observations))

if len(zero_observations) > 0:
    print(
        zero_observations[
            ["Month", "City Cleaned", "AQI_Mean", "Observation_Count"]
        ].to_string(index=False)
    )


# STEP 5: Check duplicate city-month records

duplicate_count = df.duplicated(
    subset=["City Cleaned", "Month"]
).sum()

print("\n\nDUPLICATE CHECK")
print("Duplicate city-month records:", duplicate_count)


# STEP 6: Check observation count statistics

print("\n\nOBSERVATION COUNT STATISTICS")

print(
    df.groupby("City Cleaned")["Observation_Count"]
    .agg(["min", "max", "mean", "sum"])
    .round(2)
    .to_string()
)


# STEP 7: Check AQI value range

print("\n\nAQI VALUE RANGE")

print("Minimum monthly AQI:", df["AQI_Mean"].min())
print("Maximum monthly AQI:", df["AQI_Mean"].max())

invalid_aqi = df[
    (df["AQI_Mean"] < 0) |
    (df["AQI_Mean"] > 500)
]

print("Invalid monthly AQI records:", len(invalid_aqi))


# STEP 8: Final summary

print("\n\nFINAL DATA QUALITY SUMMARY")

print("Total records:", len(df))
print("Total cities:", df["City Cleaned"].nunique())
print("Missing AQI values:", df["AQI_Mean"].isna().sum())
print("Zero observation months:", len(zero_observations))
print("Duplicate city-month records:", duplicate_count)
print("Invalid AQI records:", len(invalid_aqi))

print("\nSTEP 2 VERIFICATION COMPLETED!")