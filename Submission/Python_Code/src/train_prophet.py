
import pandas as pd
import numpy as np
from pathlib import Path
from prophet import Prophet
from sklearn.metrics import mean_absolute_error, mean_squared_error
import warnings

warnings.filterwarnings("ignore")

# Input and output folders
input_folder = Path("data/processed/train_test")
output_folder = Path("outputs/predictions/prophet")
output_folder.mkdir(parents=True, exist_ok=True)

cities = ["Delhi", "Mumbai", "Kolkata", "Bengaluru"]
metrics = []

print("=" * 60)
print("PROPHET BASELINE MODEL TRAINING")
print("=" * 60)

for city in cities:

    print("\n" + "=" * 50)
    print("TRAINING PROPHET MODEL:", city)
    print("=" * 50)

    train_path = input_folder / f"{city.lower()}_train.csv"
    test_path = input_folder / f"{city.lower()}_test.csv"

    train_df = pd.read_csv(train_path)
    test_df = pd.read_csv(test_path)

    train_df["ds"] = pd.to_datetime(train_df["ds"])
    test_df["ds"] = pd.to_datetime(test_df["ds"])

    train_df = train_df.sort_values("ds")
    test_df = test_df.sort_values("ds")

    # Remove missing AQI observations from training only
    train_df = train_df.dropna(subset=["y"]).copy()

    actual_values = test_df["y"].to_numpy()

    if np.isnan(actual_values).any():
        raise ValueError(f"{city}: Test data contains missing AQI values.")

    print("Training observations:", len(train_df))
    print("Testing observations:", len(test_df))
    print("Training start:", train_df["ds"].min().date())
    print("Training end:", train_df["ds"].max().date())

    # Configure Prophet
    model = Prophet(
        yearly_seasonality=True,
        weekly_seasonality=False,
        daily_seasonality=False,
        seasonality_mode="additive",
        interval_width=0.95
    )

    # Train model
    model.fit(train_df[["ds", "y"]])

    print("\nProphet model fitted successfully.")

    # Predict on the exact same test dates used by ARIMA
    forecast = model.predict(test_df[["ds"]])

    predicted_values = forecast["yhat"].to_numpy()

    # Calculate evaluation metrics
    mae = mean_absolute_error(actual_values, predicted_values)
    rmse = np.sqrt(mean_squared_error(actual_values, predicted_values))
    mape = np.mean(
        np.abs((actual_values - predicted_values) / actual_values)
    ) * 100

    print("\nMODEL PERFORMANCE")
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("MAPE:", round(mape, 2), "%")

    # Save predictions and uncertainty intervals
    result_df = pd.DataFrame({
        "Month": test_df["ds"],
        "Actual_AQI": actual_values,
        "Predicted_AQI": predicted_values,
        "Lower_CI": forecast["yhat_lower"].to_numpy(),
        "Upper_CI": forecast["yhat_upper"].to_numpy()
    })

    result_path = output_folder / f"{city.lower()}_prophet_predictions.csv"
    result_df.to_csv(result_path, index=False)

    print("\nPredictions saved:", result_path)

    metrics.append({
        "City": city,
        "Model": "Prophet",
        "Training_Observations": len(train_df),
        "Testing_Observations": len(test_df),
        "MAE": mae,
        "RMSE": rmse,
        "MAPE_Percent": mape
    })

# Save overall performance summary
metrics_df = pd.DataFrame(metrics)

metrics_path = output_folder / "prophet_model_performance.csv"
metrics_df.to_csv(metrics_path, index=False)

print("\n" + "=" * 60)
print("PROPHET MODEL PERFORMANCE SUMMARY")
print("=" * 60)

print(metrics_df.round(2).to_string(index=False))

print("\nPerformance report saved:", metrics_path)
print("\nDAY 2 STEP 8 COMPLETED!")
