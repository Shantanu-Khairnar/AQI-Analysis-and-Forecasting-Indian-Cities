"""
PROJECT REPORT
AIR QUALITY INDEX (AQI) ANALYSIS & FORECASTING – INDIAN CITIES

Academic Project Report
Project Domain: Data Analytics, Time Series Analysis and Machine Learning

Note:
This report is provided as a Python (.py) file in the same format as the
sample project report. Run this file with Python to display the report
in the terminal.
"""

PROJECT_TITLE = "Air Quality Index (AQI) Analysis & Forecasting – Indian Cities"
PROJECT_DOMAIN = "Data Analytics, Time Series Forecasting and Machine Learning"

REPORT = r"""
======================================================================
1. INTRODUCTION
======================================================================

Air pollution is an important environmental concern in many Indian cities.
Air Quality Index (AQI) values provide a way to communicate the overall
air quality level and its potential impact.

The project, "Air Quality Index (AQI) Analysis & Forecasting – Indian
Cities", studies historical AQI patterns for Delhi, Mumbai, Kolkata and
Bengaluru. It uses historical city-level AQI bulletin data to perform
data cleaning, exploratory data analysis, time-series modelling and
future forecasting.

The project also compares ARIMA and Prophet forecasting approaches and
presents the historical trends and forecast results through a Streamlit
dashboard.

The project is an academic analysis based on the available dataset.
Forecast values are estimates and should not be treated as actual
observations or guaranteed future AQI values.

======================================================================
2. PROBLEM STATEMENT
======================================================================

Historical AQI information is available across multiple cities and dates.
However, the data needs to be cleaned, organized and analyzed before
meaningful comparisons and forecasts can be produced.

The project addresses this by developing a workflow that can:

- Prepare and clean the AQI bulletin dataset.
- Study AQI patterns across selected Indian cities.
- Analyze monthly and yearly AQI trends.
- Compare time-series forecasting models.
- Generate estimates for future periods.
- Examine forecast uncertainty.
- Present results through an interactive dashboard.

======================================================================
3. PROJECT OBJECTIVES
======================================================================

The main objectives are:

1. Analyze historical AQI data for four Indian cities.
2. Clean and prepare the raw dataset for analysis.
3. Perform exploratory data analysis (EDA).
4. Study monthly and yearly AQI trends.
5. Prepare monthly time-series data for forecasting.
6. Train and compare ARIMA and Prophet models.
7. Evaluate model performance using MAE, RMSE and MAPE.
8. Generate forecasts for the period 2024–2028.
9. Analyze forecast uncertainty using prediction intervals.
10. Develop a Streamlit dashboard to present the findings.

======================================================================
4. DATASET DESCRIPTION
======================================================================

Dataset:
India AQI Bulletins – 2015 to 2023

Source:
Zenodo dataset compiled from Central Pollution Control Board (CPCB)
daily AQI bulletins.

DOI:
10.5281/zenodo.11146316

Source URL:
https://zenodo.org/records/11146316

Original dataset details:
- Original records: 299,974
- Original columns: 6
- Date range: 1 May 2015 to 31 December 2023
- Number of cities in the original dataset: 277

Selected cities:
- Delhi
- Mumbai
- Kolkata
- Bengaluru

Selected-city records:
- Delhi: 3,143
- Bengaluru: 3,120
- Mumbai: 2,884
- Kolkata: 2,510
- Total: 11,657 records

Original columns include:
- date
- City
- No. Stations
- Air Quality
- Index Value
- Prominent Pollutant

Important dataset scope:
The dataset contains city-level AQI bulletin records. The Prominent
Pollutant field is categorical. This project does not treat it as a
numeric pollutant concentration measurement for PM2.5, PM10, NO2 or SO2.

The historical dataset ends on 31 December 2023. Therefore, model
estimates for 2024–2026 are not actual observed AQI values from this
dataset.

======================================================================
5. TECHNOLOGY STACK
======================================================================

Python:
Used as the main programming language.

Pandas:
Used for data loading, cleaning, transformation and analysis.

NumPy:
Used for numerical operations.

Matplotlib and Seaborn:
Used for exploratory data analysis and visualizations.

Statsmodels:
Used for ARIMA time-series modelling.

Prophet:
Used for time-series forecasting and uncertainty intervals.

Scikit-learn:
Installed in the project environment for machine-learning utilities.

Streamlit:
Used to build the interactive AQI dashboard.

Plotly:
Used for interactive visualizations where required by the dashboard.

PowerShell and VS Code:
Used for project development and execution in the local environment.

Google Colab:
Used to train Prophet models because the local Windows environment
encountered a CmdStan execution restriction.

======================================================================
6. PROJECT STRUCTURE
======================================================================

AQI Project/
|
|-- app/
|   |-- dashboard.py
|
|-- data/
|   |-- raw/
|   |   |-- India_AQI_Bulletins_Master.csv
|   |
|   |-- processed/
|       |-- aqi_four_cities_cleaned.csv
|       |-- monthly_aqi_timeseries.csv
|       |-- forecasting/
|       |-- train_test/
|
|-- docs/
|   |-- Day1_Final_Verification.txt
|   |-- EDA_Findings.txt
|   |-- Model_Evaluation_and_Limitations.txt
|   |-- Project_Documentation.txt
|
|-- outputs/
|   |-- analysis/
|   |-- predictions/
|   |   |-- arima/
|   |   |-- prophet/
|   |   |-- final_forecasts/
|   |
|   |-- visualizations/
|       |-- forecasting/
|
|-- src/
|   |-- analyze_forecast_uncertainty.py
|   |-- compare_models.py
|   |-- create_model_evaluation_report.py
|   |-- train_arima.py
|   |-- train_prophet.py
|   |-- verify_day2.py
|   |-- visualize_forecasts.py
|
|-- clean_stations.py
|-- inspect_stations.py
|-- prepare_forecasting_data.py
|-- prepare_timeseries.py
|-- split_timeseries.py
|-- verify_timeseries.py

The project also contains a local virtual environment and temporary
development files. These are not required as part of the source-code
submission.

======================================================================
7. DATA PREPROCESSING
======================================================================

The raw AQI dataset was loaded and inspected before analysis.

The preprocessing workflow included:

1. Selecting records for Delhi, Mumbai, Kolkata and Bengaluru.
2. Converting and checking date values.
3. Checking missing values.
4. Standardizing air-quality category text.
5. Cleaning station-count information.
6. Standardizing prominent pollutant labels.
7. Checking duplicate records and city-date combinations.
8. Saving the cleaned selected-city dataset.

The cleaned dataset contains 11,657 records and 10 columns.

Output:
data/processed/aqi_four_cities_cleaned.csv

======================================================================
8. EXPLORATORY DATA ANALYSIS
======================================================================

Exploratory Data Analysis was performed to understand the AQI patterns
in the four selected cities.

The analysis included:

- City-wise AQI summary.
- AQI category distribution.
- City-wise AQI category distribution.
- Monthly AQI trends.
- Yearly AQI trends.
- Visual comparisons across cities.

The following analysis files were generated:

- city_wise_aqi_summary.csv
- aqi_category_distribution.csv
- city_wise_category_distribution.csv
- monthly_aqi_trends.csv
- yearly_aqi_trends.csv

EDA findings were saved in:
docs/EDA_Findings.txt

The EDA stage was completed and verified.

======================================================================
9. TIME-SERIES DATA PREPARATION
======================================================================

Daily AQI records were grouped by city and month to calculate monthly
mean AQI values.

The monthly time-series dataset contains:
- Month
- City Cleaned
- AQI_Mean
- Observation_Count

The generated monthly dataset has 399 rows.

Five city-month observations are missing, all for Kolkata, from
November 2017 to March 2018. These missing months were retained as
missing observations in the monthly time series rather than being
silently filled with fabricated AQI values.

The data was then prepared for forecasting and divided chronologically
into training and testing periods.

The training data generally ends in 2022, while the test period covers
the remaining observed months through December 2023.

======================================================================
10. FORECASTING MODELS
======================================================================

Two forecasting approaches were evaluated.

10.1 ARIMA

ARIMA is a statistical time-series model. The project used an
ARIMA(1,1,1) configuration for the four selected cities.

10.2 Prophet

Prophet was used to model monthly AQI trends. The baseline model used
yearly seasonality and generated prediction intervals.

Prophet models were first evaluated on a chronological holdout test
period. After model comparison, separate Prophet models were trained
using all available valid historical monthly observations for each
city to generate future estimates.

The full-history training observation counts were:
- Delhi: 104
- Mumbai: 101
- Kolkata: 85
- Bengaluru: 104

======================================================================
11. MODEL EVALUATION AND COMPARISON
======================================================================

The models were evaluated using:

MAE (Mean Absolute Error):
Measures the average absolute difference between actual and predicted
values.

RMSE (Root Mean Squared Error):
Measures prediction error while giving larger errors more weight.

MAPE (Mean Absolute Percentage Error):
Expresses absolute prediction error as a percentage, where applicable.

Chronological holdout test results:

City       ARIMA MAE    Prophet MAE
Delhi       77.52         26.81
Mumbai      63.00         15.57
Kolkata     68.95         20.53
Bengaluru   29.68         11.90

Additional Prophet results:

City       Prophet RMSE    Prophet MAPE
Delhi          35.59          14.06%
Mumbai         20.98          12.49%
Kolkata        25.54          24.95%
Bengaluru      14.37          16.96%

Prophet produced lower MAE and RMSE than the tested ARIMA(1,1,1)
configuration for all four cities on this particular chronological
holdout split.

This result applies to the models and test period used in this project.
It does not prove that Prophet will always outperform ARIMA on other
datasets or time periods.

The model comparison output was saved as:
outputs/predictions/model_comparison.csv

======================================================================
12. FUTURE AQI FORECASTING
======================================================================

After model evaluation, Prophet was retrained using all valid historical
monthly observations available for each city.

Monthly estimates were generated for January 2024 to December 2028.
Separate forecast files for 2027–2028 were also saved.

Approximate annual mean forecast values:

City        2027       2028
Delhi       194.15     192.22
Mumbai      128.88     128.96
Kolkata      90.33      85.10
Bengaluru    66.12      67.85

These values are model estimates, not observed AQI measurements.
The source dataset ends in December 2023, so the 2024–2026 estimates
must not be presented as actual historical observations.

Annual averages summarize the model's estimated yearly mean. They do
not mean that every month in that year belongs to the same AQI category.

======================================================================
13. FORECAST UNCERTAINTY ANALYSIS
======================================================================

Prophet provides lower and upper prediction interval estimates.

The project calculated interval width using:

Interval Width = Upper 95% Interval - Lower 95% Interval

The analysis was performed for each city and forecast year.

Approximate average interval widths:

City        2027       2028
Delhi        97.86      99.27
Mumbai       58.74      59.09
Kolkata     102.07     105.63
Bengaluru    49.50      50.01

Kolkata had the widest forecast interval among the four cities in
this analysis, while Bengaluru had the narrowest.

Prediction intervals communicate uncertainty. Wider intervals indicate
greater spread in the model's forecast range. Forecasts several years
beyond the observed data should be interpreted cautiously.

The uncertainty analysis outputs were saved under:
outputs/analysis/forecasting/

======================================================================
14. FORECAST VISUALIZATION
======================================================================

Historical AQI values and future forecast estimates were visualized
for all four cities.

The forecast charts include:
- Historical monthly AQI observations.
- Prophet forecast estimates.
- 95% prediction interval bands.
- Forecast start marker.
- AQI category reference thresholds.

The charts were saved under:
outputs/visualizations/forecasting/

Four city-wise forecast visualizations were generated:
- Delhi
- Mumbai
- Kolkata
- Bengaluru

======================================================================
15. STREAMLIT DASHBOARD
======================================================================

A Streamlit dashboard was developed to present the project results.

Dashboard file:
app/dashboard.py

The dashboard includes:

- City selection.
- Latest available historical AQI information.
- Historical average AQI.
- Forecast summary indicators.
- Historical monthly AQI trend.
- 2024–2028 Prophet forecast visualization.
- Forecast uncertainty interval.
- ARIMA and Prophet model comparison.
- Four-city historical AQI comparison.
- AQI category distribution based on monthly mean AQI values.
- Year-wise AQI analysis.
- Forecast data table.
- City-wise observations and recommendations.
- Data-source and forecast limitations.

The dashboard is run locally using:

python -m streamlit run app/dashboard.py

The dashboard was run successfully during project development.

======================================================================
16. TESTING AND VERIFICATION
======================================================================

The project included data checks, output checks and model verification.

Day 1:
The data cleaning and EDA stage was verified successfully.

Day 2:
The forecasting stage was verified with:
- Total checks: 19
- Passed: 19
- Failed: 0

The final verification output confirmed:
DAY 2 PROJECT VERIFICATION SUCCESSFUL!

The Streamlit dashboard was also opened and its main sections were
checked during development.

======================================================================
17. LIMITATIONS
======================================================================

1. The source dataset ends on 31 December 2023.
2. The data contains city-level AQI bulletin values, not station-level
   numeric pollutant concentration measurements.
3. The Prominent Pollutant field is categorical and is not used as a
   numeric pollutant concentration variable.
4. Five monthly AQI observations are missing for Kolkata in the
   historical time series.
5. Model evaluation uses one chronological holdout split.
6. Forecast performance may change with different training periods,
   model settings or new observations.
7. Forecast uncertainty increases when projecting further beyond the
   observed data.
8. Forecast estimates are not guaranteed future AQI values.
9. Annual mean AQI does not represent every daily or monthly condition.
10. The project focuses on four selected cities and does not represent
    every city in India.

======================================================================
18. FUTURE SCOPE
======================================================================

Possible improvements include:

- Updating the dataset with newer CPCB observations.
- Including more Indian cities.
- Using station-level pollutant concentration datasets where available.
- Evaluating additional forecasting models.
- Applying rolling-origin or multiple-period validation.
- Comparing model performance across different forecast horizons.
- Improving the dashboard with additional filters and views.
- Deploying the dashboard for wider access.
- Studying relationships between AQI and weather variables when
  reliable supporting datasets are available.

======================================================================
19. CONCLUSION
======================================================================

The project, "Air Quality Index (AQI) Analysis & Forecasting – Indian
Cities", demonstrates a complete data analysis and forecasting workflow
using historical AQI bulletin data for Delhi, Mumbai, Kolkata and
Bengaluru.

The work includes data cleaning, exploratory data analysis, monthly
time-series preparation, ARIMA and Prophet model evaluation, future
forecasting, uncertainty analysis and Streamlit dashboard development.

On the chronological holdout test period used in this project, Prophet
recorded lower MAE and RMSE than the selected ARIMA(1,1,1) model for
each of the four cities.

The project also highlights the importance of interpreting forecasts
with their uncertainty intervals and understanding the limitations of
the available dataset.

======================================================================
20. REFERENCES
======================================================================

1. India AQI Bulletins – 2015 to 2023, Zenodo:
   https://doi.org/10.5281/zenodo.11146316

2. Central Pollution Control Board (CPCB):
   https://cpcb.nic.in/

3. Python Documentation:
   https://docs.python.org/3/

4. Pandas Documentation:
   https://pandas.pydata.org/docs/

5. NumPy Documentation:
   https://numpy.org/doc/

6. Matplotlib Documentation:
   https://matplotlib.org/stable/

7. Statsmodels Documentation:
   https://www.statsmodels.org/

8. Prophet Documentation:
   https://facebook.github.io/prophet/

9. Streamlit Documentation:
   https://docs.streamlit.io/

======================================================================
END OF PROJECT REPORT
======================================================================
"""


def display_report():
    """Print the complete AQI project report in the terminal."""
    print(REPORT)


if __name__ == "__main__":
    display_report()
