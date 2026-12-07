
import pandas as pd
import numpy as np
from pathlib import Path

# Folder configuration
input_folder = Path("outputs/predictions/final_forecasts")
output_folder = Path("outputs/analysis/forecasting")

output_folder.mkdir(parents=True, exist_ok=True)

cities = ["Delhi", "Mumbai", "Kolkata", "Bengaluru"]

all_results = []

print("=" * 70)
print("AQI FORECAST UNCERTAINTY ANALYSIS")
print("=" * 70)

for city in cities:

    print("\n" + "=" * 55)
    print("CITY:", city.upper())
    print("=" * 55)

    file_path = (
        input_folder /
        f"{city.lower()}_forecast_2024_2028.csv"
    )

    df = pd.read_csv(file_path)

    df["Month"] = pd.to_datetime(df["Month"])

    # Calculate uncertainty using original Prophet intervals
    df["Interval_Width"] = (
        df["Upper_95_CI"] - df["Lower_95_CI"]
    )

    df["Interval_Width_Percent"] = np.where(
        df["Predicted_AQI"] != 0,
        (df["Interval_Width"] / df["Predicted_AQI"].abs()) * 100,
        np.nan
    )

    # Year-wise uncertainty analysis
    df["Year"] = df["Month"].dt.year

    yearly_summary = df.groupby("Year").agg(
        Average_Predicted_AQI=("Predicted_AQI", "mean"),
        Average_Lower_95_CI=("Lower_95_CI", "mean"),
        Average_Upper_95_CI=("Upper_95_CI", "mean"),
        Average_Interval_Width=("Interval_Width", "mean"),
        Median_Interval_Width=("Interval_Width", "median"),
        Maximum_Interval_Width=("Interval_Width", "max"),
        Average_Interval_Width_Percent=(
            "Interval_Width_Percent", "mean"
        )
    ).reset_index()

    yearly_summary.insert(0, "City", city)

    all_results.append(yearly_summary)

    print("\nYEAR-WISE UNCERTAINTY SUMMARY")

    print(
        yearly_summary.round(2).to_string(index=False)
    )

    # Save individual city uncertainty report
    city_output_path = (
        output_folder /
        f"{city.lower()}_uncertainty_analysis.csv"
    )

    yearly_summary.to_csv(
        city_output_path,
        index=False
    )

    print("\nSaved:", city_output_path)

# Combine all city results
final_summary = pd.concat(
    all_results,
    ignore_index=True
)

# Save combined report
final_path = (
    output_folder /
    "all_cities_uncertainty_analysis.csv"
)

final_summary.to_csv(
    final_path,
    index=False
)

# Display target forecast years
target_summary = final_summary[
    final_summary["Year"].isin([2027, 2028])
]

print("\n" + "=" * 70)
print("2027-2028 FORECAST UNCERTAINTY COMPARISON")
print("=" * 70)

print(
    target_summary.round(2).to_string(index=False)
)

print("\nCombined uncertainty report saved:", final_path)

print("\nFORECAST UNCERTAINTY ANALYSIS COMPLETED!")
