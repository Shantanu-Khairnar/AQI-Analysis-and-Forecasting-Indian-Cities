
import pandas as pd
from pathlib import Path

# Input paths
comparison_path = Path(
    "outputs/predictions/model_comparison.csv"
)

uncertainty_path = Path(
    "outputs/analysis/forecasting/all_cities_uncertainty_analysis.csv"
)

forecast_path = Path(
    "outputs/predictions/final_forecasts/all_cities_annual_forecast_summary.csv"
)

# Output folder
output_folder = Path("docs")
output_folder.mkdir(parents=True, exist_ok=True)

# Load reports
comparison = pd.read_csv(comparison_path)
uncertainty = pd.read_csv(uncertainty_path)
forecast = pd.read_csv(forecast_path)

# Select target years
target_uncertainty = uncertainty[
    uncertainty["Year"].isin([2027, 2028])
].copy()

# Create documentation
report = []

report.append("=" * 75)
report.append("AQI FORECASTING - MODEL EVALUATION AND LIMITATIONS REPORT")
report.append("=" * 75)

report.append("\n1. PROJECT OVERVIEW")
report.append(
    "This project analyzes historical monthly AQI data for Delhi, "
    "Mumbai, Kolkata and Bengaluru."
)

report.append(
    "The historical dataset covers May 2015 to December 2023."
)

report.append(
    "ARIMA and Prophet models were evaluated using chronological "
    "train-test splits."
)

report.append(
    "Prophet was retrained using all available valid historical "
    "observations to generate forecasts for 2024-2028."
)

report.append("\n2. MODEL PERFORMANCE COMPARISON")

report.append(
    comparison.round(2).to_string(index=False)
)

report.append("\n3. SELECTED MODEL")

report.append(
    "Prophet was selected for all four cities because it achieved "
    "lower MAE and RMSE than the ARIMA baseline on the held-out "
    "test periods."
)

report.append(
    "This selection is based on the evaluated test period and "
    "does not guarantee better performance in every future period."
)

report.append("\n4. ANNUAL AQI FORECASTS")

report.append(
    forecast.round(2).to_string(index=False)
)

report.append("\n5. FORECAST UNCERTAINTY - 2027 AND 2028")

report.append(
    target_uncertainty[
        [
            "City",
            "Year",
            "Average_Predicted_AQI",
            "Average_Lower_95_CI",
            "Average_Upper_95_CI",
            "Average_Interval_Width"
        ]
    ].round(2).to_string(index=False)
)

report.append("\n6. KEY FINDINGS")

report.append(
    "- Prophet achieved lower MAE and RMSE for all four cities "
    "in the selected test period."
)

report.append(
    "- Bengaluru showed the lowest average forecast interval width "
    "among the four cities."
)

report.append(
    "- Kolkata showed the widest forecast intervals, indicating "
    "greater model uncertainty."
)

report.append(
    "- Delhi's projected annual average AQI remained comparatively "
    "high in 2027 and 2028."
)

report.append("\n7. PROJECT LIMITATIONS")

report.append(
    "1. Historical source data ends in December 2023."
)

report.append(
    "2. Predictions for 2024-2028 are model estimates, not actual "
    "observed AQI values."
)

report.append(
    "3. Long-range forecasts are subject to substantial uncertainty "
    "and changes in environmental conditions."
)

report.append(
    "4. The dataset contains city-level AQI values and prominent "
    "pollutant labels, not numerical pollutant concentration readings."
)

report.append(
    "5. Five Kolkata monthly observations were missing and were "
    "excluded from model fitting."
)

report.append(
    "6. The evaluation used one chronological train-test split. "
    "Additional rolling-origin validation would strengthen the results."
)

report.append(
    "7. Prophet prediction intervals are model-based uncertainty "
    "estimates, not guaranteed confidence limits for actual future AQI."
)

report.append(
    "8. AQI forecasts do not establish the causes of future pollution "
    "changes or prove the effectiveness of environmental policies."
)

report.append("\n8. FUTURE IMPROVEMENTS")

report.append(
    "- Collect verified AQI observations for 2024-2026 for "
    "retrospective forecast validation."
)

report.append(
    "- Perform rolling-origin time-series cross-validation."
)

report.append(
    "- Explore additional forecasting models and parameter tuning."
)

report.append(
    "- Integrate numerical pollutant concentration data from "
    "verified monitoring sources."
)

report.append(
    "- Update models as new observations become available."
)

report.append("\n9. CONCLUSION")

report.append(
    "The project successfully developed a city-wise AQI forecasting "
    "workflow using ARIMA and Prophet, evaluated their baseline "
    "performance, and generated long-range monthly AQI projections "
    "for four major Indian cities."
)

report.append(
    "The forecasts should be interpreted as exploratory model "
    "projections rather than guaranteed future air-quality outcomes."
)

report.append("\n" + "=" * 75)
report.append("END OF MODEL EVALUATION REPORT")
report.append("=" * 75)

# Save report
report_path = output_folder / "Model_Evaluation_and_Limitations.txt"

with open(report_path, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

print("MODEL EVALUATION REPORT CREATED SUCCESSFULLY!")
print("Saved at:", report_path)
print("\nSections included:", len(report))

