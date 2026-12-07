
import pandas as pd
import numpy as np
from pathlib import Path
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_absolute_error, mean_squared_error
import warnings

warnings.filterwarnings("ignore")

# STEP 1: Define paths and cities

input_folder = Path("data/processed/train_test")

output_folder = Path("outputs/predictions/arima")

output_folder.mkdir(parents=True, exist_ok=True)

cities = ["Delhi", "Mumbai", "Kolkata", "Bengaluru"]

metrics = []

print("=" * 60)
print("ARIMA BASELINE MODEL TRAINING")
print("=" * 60)


# STEP 2: Train ARIMA model separately for each city

for city in cities:

    print("\n" + "=" * 50)
    print("TRAINING MODEL:", city)
    print("=" * 50)

    train_path = input_folder / f"{city.lower()}_train.csv"
    test_path = input_folder / f"{city.lower()}_test.csv"

    train_df = pd.read_csv(train_path)
    test_df = pd.read_csv(test_path)

    train_df["ds"] = pd.to_datetime(train_df["ds"])
    test_df["ds"] = pd.to_datetime(test_df["ds"])

    train_df = train_df.sort_values("ds")
    test_df = test_df.sort_values("ds")

    # Preserve the monthly calendar frequency
    train_index = pd.date_range(
        start=train_df["ds"].min(),
        periods=len(train_df),
        freq="MS"
    )

    train_series = pd.Series(
        train_df["y"].to_numpy(),
        index=train_index,
        name="AQI"
    )

    actual_values = test_df["y"].to_numpy()

    if np.isnan(actual_values).any():
        raise ValueError(
            f"{city}: Test data contains missing AQI values."
        )

    print("Training observations:", train_series.notna().sum())
    print("Missing training observations:", train_series.isna().sum())
    print("Testing observations:", len(actual_values))

    # STEP 3: Fit ARIMA(1,1,1) using state-space estimation

    model = SARIMAX(
        train_series,
        order=(1, 1, 1),
        seasonal_order=(0, 0, 0, 0),
        enforce_stationarity=False,
        enforce_invertibility=False
    )

    fitted_model = model.fit(
        disp=False,
        maxiter=200
    )

    print("\nModel fitted successfully.")
    print("ARIMA order: (1, 1, 1)")
    print("AIC:", round(fitted_model.aic, 2))

    # STEP 4: Forecast the testing period

    forecast_result = fitted_model.get_forecast(
        steps=len(test_df)
    )

    predicted_values = np.asarray(
        forecast_result.predicted_mean
    )

    confidence_intervals = np.asarray(
        forecast_result.conf_int()
    )

    # STEP 5: Calculate evaluation metrics

    mae = mean_absolute_error(
        actual_values,
        predicted_values
    )

    rmse = np.sqrt(
        mean_squared_error(
            actual_values,
            predicted_values
        )
    )

    mape = np.mean(
        np.abs(
            (actual_values - predicted_values) / actual_values
        )
    ) * 100

    print("\nMODEL PERFORMANCE")
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("MAPE:", round(mape, 2), "%")

    # STEP 6: Save actual vs predicted values

    result_df = pd.DataFrame({
        "Month": test_df["ds"],
        "Actual_AQI": actual_values,
        "Predicted_AQI": predicted_values,
        "Lower_CI": confidence_intervals[:, 0],
        "Upper_CI": confidence_intervals[:, 1]
    })

    result_path = output_folder / (
        f"{city.lower()}_arima_predictions.csv"
    )

    result_df.to_csv(result_path, index=False)

    print("\nPredictions saved:", result_path)

    # STEP 7: Store performance metrics

    metrics.append({
        "City": city,
        "Model": "ARIMA(1,1,1)",
        "Training_Observations": int(train_series.notna().sum()),
        "Testing_Observations": len(actual_values),
        "MAE": mae,
        "RMSE": rmse,
        "MAPE_Percent": mape,
        "AIC": fitted_model.aic
    })


# STEP 8: Save combined performance report

metrics_df = pd.DataFrame(metrics)

metrics_path = output_folder / "arima_model_performance.csv"

metrics_df.to_csv(metrics_path, index=False)

print("\n" + "=" * 60)
print("ARIMA MODEL PERFORMANCE SUMMARY")
print("=" * 60)

print(
    metrics_df.round(2).to_string(index=False)
)

print("\nPerformance report saved:", metrics_path)

print("\nDAY 2 STEP 6 COMPLETED!")