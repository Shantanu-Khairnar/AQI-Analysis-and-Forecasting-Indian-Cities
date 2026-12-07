
import pandas as pd
from pathlib import Path

# Input file paths
arima_path = Path("outputs/predictions/arima/arima_model_performance.csv")
prophet_path = Path("outputs/predictions/prophet/prophet_model_performance.csv")

# Output folder
output_folder = Path("outputs/predictions")
output_folder.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print("ARIMA VS PROPHET MODEL COMPARISON")
print("=" * 65)

# Load model performance reports
arima_df = pd.read_csv(arima_path)
prophet_df = pd.read_csv(prophet_path)

# Display original reports
print("\nARIMA PERFORMANCE:")
print(arima_df.round(2).to_string(index=False))

print("\nPROPHET PERFORMANCE:")
print(prophet_df.round(2).to_string(index=False))

# Merge both model results by city
comparison_df = pd.merge(
    arima_df,
    prophet_df,
    on="City",
    suffixes=("_ARIMA", "_Prophet")
)

# Compare evaluation metrics
comparison_df = comparison_df[
    [
        "City",
        "MAE_ARIMA",
        "MAE_Prophet",
        "RMSE_ARIMA",
        "RMSE_Prophet",
        "MAPE_Percent_ARIMA",
        "MAPE_Percent_Prophet"
    ]
]

# Determine the better model using MAE and RMSE
def select_better_model(row):

    arima_score = (
        row["MAE_ARIMA"] + row["RMSE_ARIMA"]
    ) / 2

    prophet_score = (
        row["MAE_Prophet"] + row["RMSE_Prophet"]
    ) / 2

    if prophet_score < arima_score:
        return "Prophet"
    elif arima_score < prophet_score:
        return "ARIMA"
    else:
        return "Tie"

comparison_df["Better_Model"] = comparison_df.apply(
    select_better_model,
    axis=1
)

# Save comparison report
output_path = output_folder / "model_comparison.csv"

comparison_df.to_csv(output_path, index=False)

print("\n" + "=" * 65)
print("FINAL MODEL COMPARISON")
print("=" * 65)

print(comparison_df.round(2).to_string(index=False))

print("\nComparison report saved:", output_path)

print("\nMODEL COMPARISON COMPLETED!")
