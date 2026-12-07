
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# File paths
historical_path = Path("data/processed/monthly_aqi_timeseries.csv")

forecast_folder = Path("outputs/predictions/final_forecasts")

output_folder = Path("outputs/visualizations/forecasting")
output_folder.mkdir(parents=True, exist_ok=True)

cities = ["Delhi", "Mumbai", "Kolkata", "Bengaluru"]

# Load historical dataset
historical_df = pd.read_csv(historical_path)

historical_df["Month"] = pd.to_datetime(
    historical_df["Month"]
)

print("=" * 65)
print("HISTORICAL AND FUTURE AQI VISUALIZATION")
print("=" * 65)

for city in cities:

    print("\nGenerating visualization for:", city)

    # Historical data
    city_history = historical_df[
        historical_df["City Cleaned"] == city
    ].copy()

    city_history = city_history.sort_values("Month")

    # Forecast data
    forecast_path = (
        forecast_folder /
        f"{city.lower()}_forecast_2024_2028.csv"
    )

    forecast_df = pd.read_csv(forecast_path)

    forecast_df["Month"] = pd.to_datetime(
        forecast_df["Month"]
    )

    forecast_df = forecast_df.sort_values("Month")

    # Create figure
    plt.figure(figsize=(14, 7))

    # Historical AQI
    plt.plot(
        city_history["Month"],
        city_history["AQI_Mean"],
        label="Historical AQI (2015-2023)",
        linewidth=2
    )

    # Future predicted AQI
    plt.plot(
        forecast_df["Month"],
        forecast_df["Predicted_AQI_Bounded"],
        label="Prophet Forecast (2024-2028)",
        linestyle="--",
        linewidth=2
    )

    # 95% uncertainty interval
    plt.fill_between(
        forecast_df["Month"],
        forecast_df["Lower_95_CI_Bounded"],
        forecast_df["Upper_95_CI_Bounded"],
        alpha=0.2,
        label="95% Prediction Interval"
    )

    # Forecast start marker
    plt.axvline(
        pd.Timestamp("2024-01-01"),
        linestyle=":",
        linewidth=1.5,
        label="Forecast Starts"
    )

    # AQI category reference levels
    for level in [50, 100, 200, 300, 400]:
        plt.axhline(
            y=level,
            linestyle=":",
            linewidth=0.7,
            alpha=0.5
        )

    plt.title(
        f"{city} - Historical AQI and Future Forecast (2024-2028)",
        fontsize=14
    )

    plt.xlabel("Year")
    plt.ylabel("Air Quality Index (AQI)")

    plt.ylim(0, 500)

    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    # Save chart
    output_path = (
        output_folder /
        f"{city.lower()}_historical_future_forecast.png"
    )

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("Visualization saved:", output_path)

print("\n" + "=" * 65)
print("ALL FOUR FORECAST VISUALIZATIONS COMPLETED!")
print("=" * 65)
