import pandas as pd
from pathlib import Path

# STEP 1: Load cleaned AQI dataset

input_path = Path("data/processed/aqi_four_cities_cleaned.csv")

df = pd.read_csv(input_path)

print("DATASET LOADED SUCCESSFULLY")
print("Original shape:", df.shape)


# STEP 2: Prepare required columns

df["date"] = pd.to_datetime(df["date"], errors="coerce")

df["Index Value"] = pd.to_numeric(
    df["Index Value"],
    errors="coerce"
)

df["City Cleaned"] = df["City Cleaned"].astype(str).str.strip()

cities = ["Delhi", "Mumbai", "Kolkata", "Bengaluru"]

df = df[
    df["City Cleaned"].isin(cities)
].copy()

df = df.dropna(subset=["date", "Index Value"])

print("\nTARGET CITY RECORDS:", len(df))


# STEP 3: Create monthly period

df["Month"] = df["date"].dt.to_period("M")


# STEP 4: Calculate monthly AQI average and observation count

monthly_df = (
    df.groupby(["City Cleaned", "Month"])
    .agg(
        AQI_Mean=("Index Value", "mean"),
        Observation_Count=("Index Value", "count")
    )
    .reset_index()
)

monthly_df["Month"] = monthly_df["Month"].dt.to_timestamp()


# STEP 5: Create complete monthly timeline for each city

complete_monthly_data = []

for city in cities:

    city_data = monthly_df[
        monthly_df["City Cleaned"] == city
    ].copy()

    start_date = city_data["Month"].min()
    end_date = city_data["Month"].max()

    full_months = pd.date_range(
        start=start_date,
        end=end_date,
        freq="MS"
    )

    city_data = (
        city_data.set_index("Month")
        .reindex(full_months)
    )

    city_data.index.name = "Month"

    city_data["City Cleaned"] = city

    city_data["Observation_Count"] = (
        city_data["Observation_Count"].fillna(0).astype(int)
    )

    city_data = city_data.reset_index()

    complete_monthly_data.append(city_data)


# STEP 6: Combine all cities

timeseries_df = pd.concat(
    complete_monthly_data,
    ignore_index=True
)

timeseries_df = timeseries_df[
    [
        "Month",
        "City Cleaned",
        "AQI_Mean",
        "Observation_Count"
    ]
]

timeseries_df = timeseries_df.sort_values(
    ["City Cleaned", "Month"]
).reset_index(drop=True)


# STEP 7: Verify monthly dataset

print("\nMONTHLY TIME-SERIES DATASET")
print("Shape:", timeseries_df.shape)

print("\nFirst 10 records:")
print(timeseries_df.head(10).to_string(index=False))

print("\nCity-wise monthly coverage:")

for city in cities:

    city_data = timeseries_df[
        timeseries_df["City Cleaned"] == city
    ]

    print(
        city,
        "| Months:", len(city_data),
        "| Start:", city_data["Month"].min().date(),
        "| End:", city_data["Month"].max().date(),
        "| Missing AQI months:", city_data["AQI_Mean"].isna().sum()
    )


# STEP 8: Save monthly dataset

output_path = Path(
    "data/processed/monthly_aqi_timeseries.csv"
)

output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

timeseries_df.to_csv(
    output_path,
    index=False
)

print("\nMONTHLY TIME-SERIES DATASET SAVED!")
print("File:", output_path)


# STEP 9: Final verification

saved_df = pd.read_csv(output_path)

print("\nFINAL VERIFICATION")
print("Saved shape:", saved_df.shape)
print("Cities:", sorted(saved_df["City Cleaned"].unique()))
print(
    "Missing AQI values:",
    saved_df["AQI_Mean"].isna().sum()
)

print("\nDAY 2 STEP 1 COMPLETED!")