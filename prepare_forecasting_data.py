import pandas as pd
from pathlib import Path

# STEP 1: Load monthly dataset

input_path = Path("data/processed/monthly_aqi_timeseries.csv")

df = pd.read_csv(input_path)

df["Month"] = pd.to_datetime(df["Month"])

cities = ["Delhi", "Mumbai", "Kolkata", "Bengaluru"]

print("MONTHLY DATASET LOADED")
print("Shape:", df.shape)


# STEP 2: Create forecasting dataset folder

output_folder = Path("data/processed/forecasting")

output_folder.mkdir(parents=True, exist_ok=True)


# STEP 3: Prepare separate dataset for each city

for city in cities:

    print("\n" + "=" * 50)
    print("PREPARING:", city)
    print("=" * 50)

    city_df = df[
        df["City Cleaned"] == city
    ].copy()

    city_df = city_df.sort_values("Month")

    # Keep only months with valid AQI and observations
    valid_df = city_df[
        city_df["AQI_Mean"].notna() &
        (city_df["Observation_Count"] > 0)
    ].copy()

    # Create a clean forecasting dataset
    forecast_df = valid_df[
        ["Month", "AQI_Mean", "Observation_Count"]
    ].copy()

    forecast_df = forecast_df.rename(
        columns={
            "Month": "ds",
            "AQI_Mean": "y"
        }
    )

    # Verify data
    print("Total monthly records:", len(city_df))
    print("Valid monthly records:", len(forecast_df))
    print("Removed invalid months:", len(city_df) - len(forecast_df))
    print("Start date:", forecast_df["ds"].min())
    print("End date:", forecast_df["ds"].max())
    print("Missing AQI values:", forecast_df["y"].isna().sum())

    # Save individual city dataset
    output_path = output_folder / f"{city.lower()}_forecasting.csv"

    forecast_df.to_csv(output_path, index=False)

    print("Saved:", output_path)


# STEP 4: Final verification

print("\n" + "=" * 50)
print("FORECASTING DATA PREPARATION SUMMARY")
print("=" * 50)

for city in cities:

    file_path = output_folder / f"{city.lower()}_forecasting.csv"

    saved_df = pd.read_csv(file_path)

    print(
        city,
        "| Records:", len(saved_df),
        "| Missing:", saved_df["y"].isna().sum()
    )

print("\nDAY 2 STEP 3 COMPLETED!")