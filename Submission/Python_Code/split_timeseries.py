import pandas as pd
from pathlib import Path

# STEP 1: Load original monthly dataset

input_path = Path("data/processed/monthly_aqi_timeseries.csv")

df = pd.read_csv(input_path)

df["Month"] = pd.to_datetime(df["Month"])

cities = ["Delhi", "Mumbai", "Kolkata", "Bengaluru"]

print("MONTHLY DATASET LOADED")
print("Shape:", df.shape)


# STEP 2: Create output folders

output_folder = Path("data/processed/train_test")

output_folder.mkdir(parents=True, exist_ok=True)


# STEP 3: Create chronological 80-20 split

summary = []

for city in cities:

    print("\n" + "=" * 50)
    print("PROCESSING:", city)
    print("=" * 50)

    city_df = df[
        df["City Cleaned"] == city
    ].copy()

    city_df = city_df.sort_values("Month")

    # Restore complete monthly calendar timeline
    start_date = city_df["Month"].min()
    end_date = city_df["Month"].max()

    full_months = pd.date_range(
        start=start_date,
        end=end_date,
        freq="MS"
    )

    city_df = (
        city_df.set_index("Month")
        .reindex(full_months)
    )

    city_df.index.name = "ds"

    # Keep missing AQI as NaN
    city_df = city_df[
        ["AQI_Mean", "Observation_Count"]
    ].rename(columns={"AQI_Mean": "y"})

    city_df["Observation_Count"] = (
        city_df["Observation_Count"].fillna(0).astype(int)
    )

    city_df = city_df.reset_index()

    # Calculate chronological split point
    split_index = int(len(city_df) * 0.80)

    train_df = city_df.iloc[:split_index].copy()
    test_df = city_df.iloc[split_index:].copy()

    # Save train and test datasets
    train_path = output_folder / f"{city.lower()}_train.csv"
    test_path = output_folder / f"{city.lower()}_test.csv"

    train_df.to_csv(train_path, index=False)
    test_df.to_csv(test_path, index=False)

    # Summary
    print("Total calendar months:", len(city_df))
    print("Training months:", len(train_df))
    print("Testing months:", len(test_df))

    print("Training period:",
          train_df["ds"].min().date(),
          "to",
          train_df["ds"].max().date())

    print("Testing period:",
          test_df["ds"].min().date(),
          "to",
          test_df["ds"].max().date())

    print("Missing AQI in training:", train_df["y"].isna().sum())
    print("Missing AQI in testing:", test_df["y"].isna().sum())

    summary.append({
        "City": city,
        "Total_Months": len(city_df),
        "Training_Months": len(train_df),
        "Testing_Months": len(test_df),
        "Train_Start": train_df["ds"].min(),
        "Train_End": train_df["ds"].max(),
        "Test_Start": test_df["ds"].min(),
        "Test_End": test_df["ds"].max(),
        "Missing_Train_AQI": train_df["y"].isna().sum(),
        "Missing_Test_AQI": test_df["y"].isna().sum()
    })


# STEP 4: Save split summary

summary_df = pd.DataFrame(summary)

summary_path = output_folder / "train_test_summary.csv"

summary_df.to_csv(summary_path, index=False)

print("\n" + "=" * 50)
print("TRAIN-TEST SPLIT SUMMARY")
print("=" * 50)

print(summary_df.to_string(index=False))

print("\nSummary saved:", summary_path)


# STEP 5: Final verification

print("\nFINAL FILE VERIFICATION")

for city in cities:

    train_file = output_folder / f"{city.lower()}_train.csv"
    test_file = output_folder / f"{city.lower()}_test.csv"

    train_saved = pd.read_csv(train_file)
    test_saved = pd.read_csv(test_file)

    print(
        city,
        "| Train:", len(train_saved),
        "| Test:", len(test_saved),
        "| Total:", len(train_saved) + len(test_saved)
    )

print("\nDAY 2 STEP 4 COMPLETED!")