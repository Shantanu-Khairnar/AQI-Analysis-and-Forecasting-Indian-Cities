
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

checks = []
passed = 0
failed = 0


def check_file(label, relative_path, expected_rows=None):
    global passed, failed

    file_path = BASE_DIR / relative_path

    if not file_path.exists():
        print(f"[FAIL] {label}")
        print(f"       File not found: {relative_path}")
        checks.append(False)
        failed += 1
        return

    if expected_rows is not None:
        try:
            df = pd.read_csv(file_path)
            if len(df) != expected_rows:
                print(f"[FAIL] {label}")
                print(f"       Rows: {len(df)} (Expected: {expected_rows})")
                checks.append(False)
                failed += 1
                return
            print(f"[PASS] {label}")
            print(f"       Rows: {len(df)} (Expected: {expected_rows})")
        except Exception as error:
            print(f"[FAIL] {label}")
            print(f"       Error reading file: {error}")
            checks.append(False)
            failed += 1
            return
    else:
        print(f"[PASS] {label}")

    checks.append(True)
    passed += 1


print("=" * 65)
print("DAY 2 - FORECASTING PROJECT FINAL VERIFICATION")
print("=" * 65)

print("\n1. MODEL PERFORMANCE FILES")
print("-" * 65)

check_file("ARIMA performance report",
           "outputs/predictions/arima/arima_model_performance.csv", 4)

check_file("Prophet performance report",
           "outputs/predictions/prophet/prophet_model_performance.csv", 4)

check_file("Model comparison report",
           "outputs/predictions/model_comparison.csv", 4)

print("\n2. FUTURE FORECAST FILES")
print("-" * 65)

cities = ["delhi", "mumbai", "kolkata", "bengaluru"]

for city in cities:
    city_name = city.capitalize()

    check_file(
        f"{city_name} forecast 2024-2028",
        f"outputs/predictions/final_forecasts/{city}_forecast_2024_2028.csv",
        60
    )

    check_file(
        f"{city_name} forecast 2027-2028",
        f"outputs/predictions/final_forecasts/{city}_forecast_2027_2028.csv",
        24
    )

check_file(
    "All cities annual forecast summary",
    "outputs/predictions/final_forecasts/all_cities_annual_forecast_summary.csv",
    4
)

print("\n3. FORECAST UNCERTAINTY ANALYSIS")
print("-" * 65)

check_file(
    "All cities uncertainty analysis",
    "outputs/analysis/forecasting/all_cities_uncertainty_analysis.csv",
    20
)

print("\n4. FORECAST VISUALIZATIONS")
print("-" * 65)

for city in cities:
    check_file(
        f"{city.capitalize()} forecast visualization",
        f"outputs/visualizations/forecasting/{city}_historical_future_forecast.png"
    )

print("\n5. PROJECT DOCUMENTATION")
print("-" * 65)

check_file(
    "Model evaluation and limitations report",
    "docs/Model_Evaluation_and_Limitations.txt"
)

check_file(
    "Train-test summary",
    "data/processed/train_test/train_test_summary.csv"
)

print("\n" + "=" * 65)
print("FINAL VERIFICATION SUMMARY")
print("=" * 65)

print(f"Total checks : {len(checks)}")
print(f"Passed       : {passed}")
print(f"Failed       : {failed}")

if failed == 0:
    print("\nDAY 2 PROJECT VERIFICATION SUCCESSFUL!")
else:
    print("\nDAY 2 VERIFICATION NEEDS ATTENTION!")
    print("Please review the failed checks above.")

print("=" * 65)

