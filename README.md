# Air Quality Index (AQI) Analysis & Forecasting – Indian Cities

## Project Overview

This project focuses on analyzing historical Air Quality Index (AQI) data and forecasting future AQI trends for four major Indian cities: Delhi, Mumbai, Kolkata, and Bengaluru.

The project uses Python for data cleaning, exploratory data analysis, time-series modeling, and visualization. A Streamlit dashboard is developed to present historical trends, model comparisons, and future forecasts interactively.

## Objectives

- Analyze historical AQI trends across four Indian cities.
- Clean and preprocess the collected AQI dataset.
- Perform exploratory data analysis (EDA).
- Compare ARIMA and Prophet forecasting models.
- Forecast AQI trends for 2024–2028.
- Analyze forecast uncertainty.
- Develop an interactive Streamlit dashboard.

## Cities Covered

- Delhi
- Mumbai
- Kolkata
- Bengaluru

## Dataset

The project uses the India AQI Bulletins dataset covering May 2015 to December 2023.

**Source:** [India AQI Bulletins – Zenodo](https://doi.org/10.5281/zenodo.11146316)

The dataset contains city-level AQI observations and prominent pollutant information collected from CPCB daily bulletins.

**Note:** The dataset represents city-level AQI records. Prominent Pollutant is a categorical field, not a numeric pollutant concentration.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Statsmodels
- Prophet
- Scikit-learn
- Streamlit

## Project Structure

```text
AQI Project/
│
├── app/
│   └── dashboard.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   ├── Day1_Final_Verification.txt
│   ├── EDA_Findings.txt
│   ├── Model_Evaluation_and_Limitations.txt
│   └── Project_Documentation.txt
│
├── outputs/
│   ├── analysis/
│   ├── predictions/
│   └── visualizations/
│
├── src/
│   ├── analyze_forecast_uncertainty.py
│   ├── compare_models.py
│   ├── create_model_evaluation_report.py
│   ├── train_arima.py
│   ├── train_prophet.py
│   ├── verify_day2.py
│   └── visualize_forecasts.py
│
├── Submission/
│   └── Python_Code/
│
├── clean_stations.py
├── inspect_stations.py
├── prepare_forecasting_data.py
├── prepare_timeseries.py
├── split_timeseries.py
├── verify_timeseries.py
├── requirements