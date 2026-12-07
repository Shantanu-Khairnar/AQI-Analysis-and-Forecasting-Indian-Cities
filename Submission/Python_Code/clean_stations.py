
import pandas as pd

# =====================================
# STEP 1: LOAD ORIGINAL DATASET
# =====================================

df = pd.read_csv(
    "data/raw/India_AQI_Bulletins_Master.csv",
    low_memory=False
)

print("Original dataset shape:", df.shape)


# =====================================
# STEP 2: CLEAN DATE COLUMN
# =====================================

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)


# =====================================
# STEP 3: CLEAN NO. STATIONS COLUMN
# =====================================

# Preserve original values
stations = df["No. Stations"].astype("string")

# Extract numeric portion provisionally
cleaned = stations.str.extract(
    r"^\s*\(?\s*(\d+)"
)[0]

# Create separate cleaned numeric column
df["No. Stations Cleaned"] = pd.to_numeric(
    cleaned,
    errors="coerce"
).astype("Int64")


# =====================================
# STEP 4: CLEAN AIR QUALITY COLUMN
# =====================================

df["Air Quality Cleaned"] = (
    df["Air Quality"]
    .str.strip()
    .str.title()
)


# =====================================
# STEP 5: CLEAN CITY COLUMN
# =====================================

df["City Cleaned"] = df["City"].str.strip()


# =====================================
# STEP 6: VERIFY DATE COLUMN
# =====================================

print("\nDATE COLUMN VERIFICATION")

print("Date data type:", df["date"].dtype)
print("Earliest date:", df["date"].min())
print("Latest date:", df["date"].max())
print("Invalid dates:", df["date"].isna().sum())


# =====================================
# STEP 7: VERIFY STATIONS COLUMN
# =====================================

print("\nNO. STATIONS VERIFICATION")

print("Original missing values:", stations.isna().sum())

print(
    "Cleaned missing values:",
    df["No. Stations Cleaned"].isna().sum()
)

print(
    "Original column preserved:",
    "No. Stations" in df.columns
)

print(
    "Cleaned column created:",
    "No. Stations Cleaned" in df.columns
)


# =====================================
# STEP 8: VERIFY AIR QUALITY COLUMN
# =====================================

print("\nAIR QUALITY VERIFICATION")

print("Original categories:", df["Air Quality"].nunique())

print(
    "Cleaned categories:",
    df["Air Quality Cleaned"].nunique()
)

print("\nCleaned category counts:")

print(
    df["Air Quality Cleaned"].value_counts(dropna=False)
)


# =====================================
# STEP 9: VERIFY CITY COLUMN
# =====================================

print("\nCITY COLUMN VERIFICATION")

print("Original unique cities:", df["City"].nunique())

print("Cleaned unique cities:", df["City Cleaned"].nunique())

print("Missing city values:", df["City Cleaned"].isna().sum())


# =====================================
# STEP 10: FINAL DATASET CHECK
# =====================================

print("\nFINAL DATASET VERIFICATION")

print("Original dataset records:", len(df))
print("Final dataset records:", len(df))

print("\nAll verification steps completed!")



# =====================================
# STEP 11: PROMINENT POLLUTANT ANALYSIS
# =====================================

print("\nPROMINENT POLLUTANT VERIFICATION")

print(
    "Missing pollutant values:",
    df["Prominent Pollutant"].isna().sum()
)

print(
    "\nUnique pollutants:",
    df["Prominent Pollutant"].nunique()
)

print("\nPollutant frequency:")

print(
    df["Prominent Pollutant"]
    .value_counts(dropna=False)
)



# Display complete pollutant frequency list

print("\nCOMPLETE POLLUTANT FREQUENCY")

pollutant_counts = df["Prominent Pollutant"].value_counts(
    dropna=False
)

print(pollutant_counts.to_string())

print("\nTotal pollutant entries:", len(pollutant_counts))

print(
    "Unique non-missing pollutant entries:",
    df["Prominent Pollutant"].nunique()
)



# =====================================
# STEP 12: INDIVIDUAL POLLUTANT INSPECTION
# =====================================

print("\nINDIVIDUAL POLLUTANT ANALYSIS")

# Remove missing values and split combined pollutants
pollutant_series = (
    df["Prominent Pollutant"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)

# Count individual pollutant occurrences
pollutant_counts = pollutant_series.value_counts()

print("\nIndividual pollutant names and frequencies:")

print(pollutant_counts.to_string())

print(
    "\nTotal individual pollutant names:",
    pollutant_series.nunique()
)

print(
    "\nTotal pollutant occurrences:",
    len(pollutant_series)
)



# =====================================
# STEP 13: O3 AND OZONE VERIFICATION
# =====================================

print("\nO3 AND OZONE RECORD VERIFICATION")

print("\nRecords containing O3:")
print(
    df[df["Prominent Pollutant"].str.contains(
        r"\bO3\b", na=False
    )]["Prominent Pollutant"].value_counts().to_string()
)

print("\nRecords containing OZONE:")
print(
    df[df["Prominent Pollutant"].str.contains(
        r"\bOZONE\b", na=False
    )]["Prominent Pollutant"].value_counts().to_string()
)


# =====================================
# STEP 14: POLLUTANT STANDARDIZATION
# =====================================

# Preserve original pollutant column
df["Prominent Pollutant Cleaned"] = (
    df["Prominent Pollutant"]
    .str.replace(r"\bOZONE\b", "O3", regex=True)
)

print("\nPOLLUTANT STANDARDIZATION VERIFICATION")

print(
    "Original OZONE records:",
    df["Prominent Pollutant"]
    .str.contains(r"\bOZONE\b", na=False)
    .sum()
)

print(
    "OZONE records remaining after cleaning:",
    df["Prominent Pollutant Cleaned"]
    .str.contains(r"\bOZONE\b", na=False)
    .sum()
)

print(
    "Cleaned O3 records:",
    df["Prominent Pollutant Cleaned"]
    .str.contains(r"\bO3\b", na=False)
    .sum()
)

print(
    "Original column preserved:",
    "Prominent Pollutant" in df.columns
)

print(
    "Cleaned column created:",
    "Prominent Pollutant Cleaned" in df.columns
)

print(
    "Missing values after cleaning:",
    df["Prominent Pollutant Cleaned"].isna().sum()
)

print("\nCleaned individual pollutant frequencies:")

cleaned_pollutants = (
    df["Prominent Pollutant Cleaned"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)

print(cleaned_pollutants.value_counts().to_string())


# =====================================
# STEP 15: SELECT TARGET CITIES
# =====================================

target_cities = [
    "Delhi",
    "Mumbai",
    "Kolkata",
    "Bengaluru"
]

# Create separate dataset for target cities
city_df = df[
    df["City Cleaned"].isin(target_cities)
].copy()

print("\nTARGET CITY DATASET VERIFICATION")

print("Original dataset records:", len(df))
print("Target city dataset records:", len(city_df))

print("\nCity-wise record counts:")

print(
    city_df["City Cleaned"]
    .value_counts()
)

print("\nUnique cities in target dataset:")

print(
    sorted(city_df["City Cleaned"].unique())
)

print("\nTarget dataset shape:", city_df.shape)

print("\nMissing values in target dataset:")

print(city_df.isnull().sum())



# =====================================
# STEP 16: SAVE CLEANED TARGET CITY DATASET
# =====================================

from pathlib import Path

# Define output file path
output_path = Path("data/processed/aqi_four_cities_cleaned.csv")

# Create folder if it does not exist
output_path.parent.mkdir(parents=True, exist_ok=True)

# Save cleaned target city dataset
city_df.to_csv(output_path, index=False)

# Read saved file to verify
saved_df = pd.read_csv(output_path)

print("\nDATASET SAVING VERIFICATION")

print("Saved file:", output_path)
print("File exists:", output_path.exists())
print("Saved dataset shape:", saved_df.shape)

print("\nSaved city-wise records:")

print(saved_df["City Cleaned"].value_counts())

print("\nSaved columns:")

print(saved_df.columns.tolist())

print("\nCleaned dataset successfully saved!")


# =============================================
# STEP 17: COMPLETE DATA QUALITY VERIFICATION
# =============================================

import pandas as pd

# STEP 1: LOAD SAVED CLEANED DATASET

file_path = "data/processed/aqi_four_cities_cleaned.csv"

quality_df = pd.read_csv(file_path)

print("\n========== DATASET OVERVIEW ==========")

print("Dataset shape:", quality_df.shape)
print("Total records:", len(quality_df))
print("Total columns:", len(quality_df.columns))


# STEP 2: CHECK DUPLICATE RECORDS

print("\n========== DUPLICATE VERIFICATION ==========")

print(
    "Complete duplicate rows:",
    quality_df.duplicated().sum()
)

print(
    "Duplicate City-Date records:",
    quality_df.duplicated(
        subset=["City Cleaned", "date"]
    ).sum()
)


# STEP 3: CHECK MISSING VALUES

print("\n========== MISSING VALUE VERIFICATION ==========")

print(quality_df.isnull().sum())

print(
    "\nTotal missing values:",
    quality_df.isnull().sum().sum()
)


# STEP 4: VERIFY CITY-WISE DATE RANGE

print("\n========== CITY-WISE DATE RANGE ==========")

quality_df["date"] = pd.to_datetime(
    quality_df["date"],
    errors="coerce"
)

date_report = quality_df.groupby("City Cleaned")["date"].agg(
    First_Date="min",
    Last_Date="max",
    Available_Records="count"
)

print(date_report)


# STEP 5: VERIFY AQI CATEGORIES

print("\n========== AQI CATEGORY VERIFICATION ==========")

print("Unique AQI categories:")

print(
    sorted(
        quality_df["Air Quality Cleaned"]
        .dropna()
        .unique()
    )
)

print("\nCategory-wise record counts:")

print(
    quality_df["Air Quality Cleaned"]
    .value_counts(dropna=False)
)


# STEP 6: VERIFY AQI INDEX VALUES

print("\n========== AQI INDEX VALUE VERIFICATION ==========")

print(
    "Minimum AQI:",
    quality_df["Index Value"].min()
)

print(
    "Maximum AQI:",
    quality_df["Index Value"].max()
)

print("\nAQI statistical summary:")

print(
    quality_df["Index Value"].describe()
)


# STEP 7: CHECK INVALID AQI VALUES

print("\n========== INVALID AQI VALUE CHECK ==========")

invalid_aqi = quality_df[
    (quality_df["Index Value"] < 0) |
    (quality_df["Index Value"] > 500)
]

print("Records outside 0-500 range:", len(invalid_aqi))


# STEP 8: FINAL DATA QUALITY SUMMARY

print("\n========== FINAL DATA QUALITY SUMMARY ==========")

print("Total records:", len(quality_df))

print(
    "Total cities:",
    quality_df["City Cleaned"].nunique()
)

print(
    "Duplicate rows:",
    quality_df.duplicated().sum()
)

print(
    "Missing values:",
    quality_df.isnull().sum().sum()
)

print(
    "Invalid AQI values:",
    len(invalid_aqi)
)

print("\nDATA QUALITY VERIFICATION COMPLETED!")


# =============================================
# STEP 18: EXPLORATORY DATA ANALYSIS (EDA)
# =============================================

import pandas as pd
from pathlib import Path

# STEP 1: LOAD CLEANED DATASET

file_path = "data/processed/aqi_four_cities_cleaned.csv"

eda_df = pd.read_csv(file_path)

eda_df["date"] = pd.to_datetime(
    eda_df["date"],
    errors="coerce"
)

eda_df["Year"] = eda_df["date"].dt.year
eda_df["Month"] = eda_df["date"].dt.month
eda_df["Month Name"] = eda_df["date"].dt.month_name()

print("\n========== EDA DATASET OVERVIEW ==========")

print("Dataset shape:", eda_df.shape)
print("Cities:", sorted(eda_df["City Cleaned"].unique()))


# STEP 2: CITY-WISE AQI STATISTICS

print("\n========== CITY-WISE AQI STATISTICS ==========")

city_aqi_summary = eda_df.groupby("City Cleaned")["Index Value"].agg(
    Average_AQI="mean",
    Minimum_AQI="min",
    Maximum_AQI="max",
    Median_AQI="median",
    Total_Records="count"
).round(2)

print(city_aqi_summary)


# STEP 3: OVERALL AQI CATEGORY DISTRIBUTION

print("\n========== OVERALL AQI CATEGORY DISTRIBUTION ==========")

category_distribution = (
    eda_df["Air Quality Cleaned"]
    .value_counts()
    .to_frame(name="Total_Records")
)

category_distribution["Percentage"] = (
    category_distribution["Total_Records"]
    / len(eda_df) * 100
).round(2)

print(category_distribution)


# STEP 4: CITY-WISE AQI CATEGORY DISTRIBUTION

print("\n========== CITY-WISE AQI CATEGORY DISTRIBUTION ==========")

city_category_distribution = pd.crosstab(
    eda_df["City Cleaned"],
    eda_df["Air Quality Cleaned"]
)

print(city_category_distribution)


# STEP 5: MONTH-WISE AVERAGE AQI

print("\n========== MONTH-WISE AVERAGE AQI ==========")

monthly_aqi = eda_df.groupby(
    ["City Cleaned", "Month", "Month Name"]
)["Index Value"].mean().round(2).reset_index()

monthly_aqi = monthly_aqi.sort_values(
    ["City Cleaned", "Month"]
)

print(monthly_aqi.to_string(index=False))


# STEP 6: YEAR-WISE AVERAGE AQI

print("\n========== YEAR-WISE AVERAGE AQI ==========")

yearly_aqi = eda_df.groupby(
    ["City Cleaned", "Year"]
)["Index Value"].agg(
    Average_AQI="mean",
    Maximum_AQI="max",
    Minimum_AQI="min",
    Total_Records="count"
).round(2).reset_index()

print(yearly_aqi.to_string(index=False))


# STEP 7: FIND CITY WITH HIGHEST AND LOWEST AVERAGE AQI

print("\n========== CITY COMPARISON ==========")

highest_aqi_city = city_aqi_summary["Average_AQI"].idxmax()
lowest_aqi_city = city_aqi_summary["Average_AQI"].idxmin()

print(
    "Highest average AQI city:",
    highest_aqi_city,
    "-",
    city_aqi_summary.loc[highest_aqi_city, "Average_AQI"]
)

print(
    "Lowest average AQI city:",
    lowest_aqi_city,
    "-",
    city_aqi_summary.loc[lowest_aqi_city, "Average_AQI"]
)


# STEP 8: SAVE EDA RESULTS

output_folder = Path("outputs/analysis")
output_folder.mkdir(parents=True, exist_ok=True)

city_aqi_summary.to_csv(
    output_folder / "city_wise_aqi_summary.csv"
)

category_distribution.to_csv(
    output_folder / "aqi_category_distribution.csv"
)

city_category_distribution.to_csv(
    output_folder / "city_wise_category_distribution.csv"
)

monthly_aqi.to_csv(
    output_folder / "monthly_aqi_trends.csv",
    index=False
)

yearly_aqi.to_csv(
    output_folder / "yearly_aqi_trends.csv",
    index=False
)


# STEP 9: FINAL VERIFICATION

print("\n========== EDA OUTPUT VERIFICATION ==========")

print("Output folder:", output_folder)
print("Saved analysis files:")

for file in sorted(output_folder.glob("*.csv")):
    print("-", file.name)

print("\nEXPLORATORY DATA ANALYSIS COMPLETED!")



# =============================================
# STEP 19: AQI DATA VISUALIZATION
# =============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# STEP 1: LOAD DATASET

file_path = "data/processed/aqi_four_cities_cleaned.csv"

viz_df = pd.read_csv(file_path)

viz_df["date"] = pd.to_datetime(
    viz_df["date"],
    errors="coerce"
)

viz_df["Year"] = viz_df["date"].dt.year
viz_df["Month"] = viz_df["date"].dt.month

# STEP 2: CREATE OUTPUT FOLDER

output_folder = Path("outputs/visualizations")
output_folder.mkdir(parents=True, exist_ok=True)

# Set visualization style
sns.set_theme(style="whitegrid")

print("\n========== AQI VISUALIZATION ==========")


# =============================================
# GRAPH 1: CITY-WISE AVERAGE AQI
# =============================================

city_average = (
    viz_df.groupby("City Cleaned")["Index Value"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=city_average.index,
    y=city_average.values
)

plt.title("City-wise Average AQI", fontsize=16)
plt.xlabel("City")
plt.ylabel("Average AQI")
plt.xticks(rotation=15)

plt.tight_layout()

plt.savefig(
    output_folder / "city_wise_average_aqi.png",
    dpi=300
)

plt.show()
plt.close()


# =============================================
# GRAPH 2: OVERALL AQI CATEGORY DISTRIBUTION
# =============================================

category_counts = (
    viz_df["Air Quality Cleaned"]
    .value_counts()
)

plt.figure(figsize=(9, 7))

plt.pie(
    category_counts.values,
    labels=category_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Overall AQI Category Distribution", fontsize=16)

plt.tight_layout()

plt.savefig(
    output_folder / "aqi_category_distribution.png",
    dpi=300
)

plt.show()
plt.close()


# =============================================
# GRAPH 3: CITY-WISE AQI CATEGORY COMPARISON
# =============================================

city_category = pd.crosstab(
    viz_df["City Cleaned"],
    viz_df["Air Quality Cleaned"]
)

category_order = [
    "Good",
    "Satisfactory",
    "Moderate",
    "Poor",
    "Very Poor",
    "Severe"
]

city_category = city_category.reindex(
    columns=category_order,
    fill_value=0
)

city_category.plot(
    kind="bar",
    stacked=True,
    figsize=(11, 7)
)

plt.title("City-wise AQI Category Comparison", fontsize=16)
plt.xlabel("City")
plt.ylabel("Number of Records")
plt.xticks(rotation=15)
plt.legend(title="AQI Category")

plt.tight_layout()

plt.savefig(
    output_folder / "city_wise_category_comparison.png",
    dpi=300
)

plt.show()
plt.close()


# =============================================
# GRAPH 4: MONTH-WISE AVERAGE AQI TREND
# =============================================

monthly_aqi = viz_df.groupby(
    ["City Cleaned", "Month"]
)["Index Value"].mean().reset_index()

plt.figure(figsize=(12, 7))

sns.lineplot(
    data=monthly_aqi,
    x="Month",
    y="Index Value",
    hue="City Cleaned",
    marker="o"
)

plt.title("Month-wise Average AQI Trend", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Average AQI")

plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)

plt.legend(title="City")
plt.tight_layout()

plt.savefig(
    output_folder / "monthly_aqi_trend.png",
    dpi=300
)

plt.show()
plt.close()


# =============================================
# GRAPH 5: YEAR-WISE AVERAGE AQI TREND
# =============================================

yearly_aqi = viz_df.groupby(
    ["Year", "City Cleaned"]
)["Index Value"].mean().reset_index()

plt.figure(figsize=(12, 7))

sns.lineplot(
    data=yearly_aqi,
    x="Year",
    y="Index Value",
    hue="City Cleaned",
    marker="o"
)

plt.title("Year-wise Average AQI Trend", fontsize=16)
plt.xlabel("Year")
plt.ylabel("Average AQI")

plt.xticks(sorted(viz_df["Year"].dropna().unique()))
plt.legend(title="City")

plt.tight_layout()

plt.savefig(
    output_folder / "yearly_aqi_trend.png",
    dpi=300
)

plt.show()
plt.close()


# =============================================
# FINAL VERIFICATION
# =============================================

print("\n========== VISUALIZATION VERIFICATION ==========")

print("Visualization folder:", output_folder)

for file in sorted(output_folder.glob("*.png")):
    print(file.name, "-", round(file.stat().st_size / 1024, 2), "KB")

print("\nTotal graphs created:", len(list(output_folder.glob("*.png"))))

print("\nAQI DATA VISUALIZATION COMPLETED!")



# =============================================
# STEP 20: EDA FINDINGS AND INSIGHTS
# =============================================

import pandas as pd
from pathlib import Path

# STEP 1: LOAD CLEANED DATASET

file_path = "data/processed/aqi_four_cities_cleaned.csv"

df = pd.read_csv(file_path)

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

df["Year"] = df["date"].dt.year
df["Month"] = df["date"].dt.month
df["Month Name"] = df["date"].dt.month_name()

# STEP 2: CITY-WISE AQI ANALYSIS

city_summary = df.groupby("City Cleaned")["Index Value"].agg(
    Average_AQI="mean",
    Minimum_AQI="min",
    Maximum_AQI="max"
).round(2)

highest_city = city_summary["Average_AQI"].idxmax()
lowest_city = city_summary["Average_AQI"].idxmin()

# STEP 3: AQI CATEGORY ANALYSIS

category_counts = df["Air Quality Cleaned"].value_counts()

most_common_category = category_counts.idxmax()

category_percentage = (
    category_counts.max() / len(df)
) * 100

# STEP 4: MONTH-WISE AQI ANALYSIS

monthly_summary = df.groupby("Month")["Index Value"].mean()

highest_month_number = monthly_summary.idxmax()

highest_month_name = pd.Timestamp(
    month=highest_month_number,
    day=1,
    year=2000
).month_name()

highest_month_aqi = round(
    monthly_summary.max(), 2
)

# STEP 5: YEAR-WISE AQI ANALYSIS

yearly_summary = df.groupby(
    ["Year", "City Cleaned"]
)["Index Value"].mean().round(2).reset_index()

# STEP 6: CREATE FINDINGS DOCUMENT

output_folder = Path("docs")
output_folder.mkdir(parents=True, exist_ok=True)

report_path = output_folder / "EDA_Findings.txt"

with open(report_path, "w", encoding="utf-8") as file:

    file.write("AIR QUALITY INDEX ANALYSIS\n")
    file.write("EDA FINDINGS AND INSIGHTS\n")
    file.write("=" * 55 + "\n\n")

    file.write("1. DATASET OVERVIEW\n")
    file.write("-" * 40 + "\n")
    file.write(f"Total records: {len(df)}\n")
    file.write(
        f"Cities analysed: "
        f"{', '.join(sorted(df['City Cleaned'].unique()))}\n"
    )
    file.write(
        f"Date range: {df['date'].min().date()} "
        f"to {df['date'].max().date()}\n\n"
    )

    file.write("2. CITY-WISE AQI STATISTICS\n")
    file.write("-" * 40 + "\n")
    file.write(city_summary.to_string())
    file.write("\n\n")

    file.write("3. CITY COMPARISON\n")
    file.write("-" * 40 + "\n")
    file.write(
        f"Highest average AQI: {highest_city} "
        f"({city_summary.loc[highest_city, 'Average_AQI']})\n"
    )
    file.write(
        f"Lowest average AQI: {lowest_city} "
        f"({city_summary.loc[lowest_city, 'Average_AQI']})\n\n"
    )

    file.write("4. AQI CATEGORY DISTRIBUTION\n")
    file.write("-" * 40 + "\n")
    file.write(category_counts.to_string())
    file.write("\n\n")

    file.write(
        f"Most frequent AQI category: {most_common_category}\n"
    )
    file.write(
        f"Share of most frequent category: "
        f"{category_percentage:.2f}%\n\n"
    )

    file.write("5. MONTH-WISE AQI ANALYSIS\n")
    file.write("-" * 40 + "\n")
    file.write(monthly_summary.to_string())
    file.write("\n\n")

    file.write(
        f"Highest average AQI month: {highest_month_name} "
        f"({highest_month_aqi})\n\n"
    )

    file.write("6. YEAR-WISE AQI ANALYSIS\n")
    file.write("-" * 40 + "\n")
    file.write(yearly_summary.to_string(index=False))
    file.write("\n\n")

    file.write("7. PROJECT OBSERVATIONS\n")
    file.write("-" * 40 + "\n")
    file.write(
        "The above findings are based on historical AQI records "
        "for the four selected Indian cities.\n"
    )
    file.write(
        "These are descriptive observations and do not establish "
        "the causes of AQI changes.\n"
    )
    file.write(
        "Monthly averages combine observations across all available "
        "years; they should not be interpreted as a single-year trend.\n"
    )

# STEP 7: VERIFY DOCUMENT

print("\n========== EDA FINDINGS VERIFICATION ==========")

print("Report file:", report_path)
print("File exists:", report_path.exists())

print("\nHighest average AQI city:", highest_city)
print("Lowest average AQI city:", lowest_city)
print("Most common AQI category:", most_common_category)
print("Highest average AQI month:", highest_month_name)

print("\nCity-wise AQI summary:")
print(city_summary)

print("\nEDA FINDINGS DOCUMENTATION COMPLETED!")



# =============================================
# STEP 21: DATASET SOURCE AND PROJECT DOCUMENTATION
# =============================================

import pandas as pd
from pathlib import Path

# STEP 1: LOAD CLEANED DATASET

file_path = "data/processed/aqi_four_cities_cleaned.csv"

df = pd.read_csv(file_path)

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

# STEP 2: COLLECT PROJECT INFORMATION

total_records = len(df)

total_cities = df["City Cleaned"].nunique()

cities = sorted(df["City Cleaned"].dropna().unique())

start_date = df["date"].min().date()
end_date = df["date"].max().date()

aqi_categories = sorted(
    df["Air Quality Cleaned"].dropna().unique()
)

# STEP 3: CREATE DOCUMENTATION FOLDER

docs_folder = Path("docs")
docs_folder.mkdir(parents=True, exist_ok=True)

documentation_path = docs_folder / "Project_Documentation.txt"

# STEP 4: WRITE PROJECT DOCUMENTATION

with open(
    documentation_path,
    "w",
    encoding="utf-8"
) as file:

    file.write("AIR QUALITY INDEX ANALYSIS AND FORECASTING\n")
    file.write("=" * 65 + "\n\n")

    file.write("1. PROJECT OVERVIEW\n")
    file.write("-" * 45 + "\n")

    file.write(
        "This project focuses on analysing historical Air Quality "
        "Index (AQI) data of selected Indian cities.\n"
    )

    file.write(
        "The objective is to understand air quality patterns, "
        "compare cities and prepare historical data for future AQI "
        "forecasting.\n\n"
    )

    file.write("2. DATASET SOURCE\n")
    file.write("-" * 45 + "\n")

    file.write("Dataset Name: India AQI Bulletins - 2015 to 2023\n")
    file.write("Source: Zenodo\n")
    file.write("DOI: 10.5281/zenodo.11146316\n")
    file.write(
        "Dataset URL: "
        "https://zenodo.org/records/11146316\n\n"
    )

    file.write("3. DATASET OVERVIEW\n")
    file.write("-" * 45 + "\n")

    file.write(f"Total records: {total_records}\n")
    file.write(f"Total selected cities: {total_cities}\n")
    file.write(f"First available date: {start_date}\n")
    file.write(f"Last available date: {end_date}\n")

    file.write(
        "Selected cities: "
        + ", ".join(cities)
        + "\n\n"
    )

    file.write("4. DATASET COLUMNS\n")
    file.write("-" * 45 + "\n")

    columns_description = {
        "date": "Date of the AQI observation",
        "City": "Name of the city",
        "No. Stations": "Number of monitoring stations",
        "Air Quality": "AQI category",
        "Index Value": "Recorded AQI numerical value",
        "Prominent Pollutant": "Reported prominent pollutant"
    }

    for column, description in columns_description.items():
        file.write(f"{column}: {description}\n")

    file.write("\n5. DATA CLEANING PROCESS\n")
    file.write("-" * 45 + "\n")

    file.write(
        "1. Converted date column into datetime format.\n"
    )

    file.write(
        "2. Preserved original station count column and "
        "created a separate cleaned numeric column.\n"
    )

    file.write(
        "3. Standardized AQI category names.\n"
    )

    file.write(
        "4. Standardized city names by removing extra spaces.\n"
    )

    file.write(
        "5. Standardized OZONE naming to O3 in the cleaned "
        "prominent pollutant column.\n"
    )

    file.write(
        "6. Selected Delhi, Mumbai, Kolkata and Bengaluru.\n"
    )

    file.write(
        "7. Preserved original columns alongside cleaned columns.\n\n"
    )

    file.write("6. EXPLORATORY DATA ANALYSIS\n")
    file.write("-" * 45 + "\n")

    file.write(
        "The project includes city-wise AQI statistics, "
        "AQI category distribution, monthly AQI trends and "
        "year-wise AQI trends.\n\n"
    )

    file.write("7. DATA VISUALIZATION\n")
    file.write("-" * 45 + "\n")

    file.write(
        "Five visualizations were created:\n"
    )

    file.write("1. City-wise average AQI bar chart.\n")
    file.write("2. Overall AQI category pie chart.\n")
    file.write("3. City-wise AQI category comparison.\n")
    file.write("4. Monthly AQI trend line chart.\n")
    file.write("5. Year-wise AQI trend line chart.\n\n")

    file.write("8. DATASET LIMITATIONS\n")
    file.write("-" * 45 + "\n")

    file.write(
        "The dataset contains city-level AQI bulletin records "
        "and prominent pollutant labels.\n"
    )

    file.write(
        "It does not provide individual numeric pollutant "
        "concentration measurements such as PM2.5, PM10, NO2 "
        "or SO2 in the selected dataset.\n"
    )

    file.write(
        "Therefore, pollutant concentration analysis cannot "
        "be performed using this dataset alone.\n"
    )

    file.write(
        "Some city-date observations are missing, so the dataset "
        "does not represent a perfectly continuous daily series.\n\n"
    )

    file.write("9. FUTURE SCOPE\n")
    file.write("-" * 45 + "\n")

    file.write(
        "1. Apply time-series forecasting models such as ARIMA "
        "and Prophet.\n"
    )

    file.write(
        "2. Compare forecasting performance using MAE and RMSE.\n"
    )

    file.write(
        "3. Develop an interactive AQI dashboard.\n"
    )

    file.write(
        "4. Integrate verified pollutant concentration data "
        "in future research.\n"
    )

    file.write(
        "5. Provide data-driven air quality insights.\n\n"
    )

    file.write("10. TECHNOLOGIES USED\n")
    file.write("-" * 45 + "\n")

    file.write("Python\n")
    file.write("Pandas\n")
    file.write("NumPy\n")
    file.write("Matplotlib\n")
    file.write("Seaborn\n")
    file.write("VS Code\n\n")

    file.write("=" * 65 + "\n")
    file.write("END OF PROJECT DOCUMENTATION\n")

# STEP 5: VERIFY DOCUMENTATION

print("\n========== DOCUMENTATION VERIFICATION ==========")

print("Documentation file:", documentation_path)
print("File exists:", documentation_path.exists())

print("Total records documented:", total_records)
print("Cities documented:", cities)

print("\nPROJECT DOCUMENTATION CREATED SUCCESSFULLY!")



# =============================================
# STEP 22: FINAL DAY 1 PROJECT VERIFICATION
# =============================================

from pathlib import Path

# STEP 1: DEFINE PROJECT FOLDERS

project_folders = [
    "app",
    "data/raw",
    "data/processed",
    "docs",
    "models",
    "notebooks",
    "outputs",
    "outputs/predictions",
    "outputs/visualizations",
    "outputs/analysis",
    "src"
]

print("\n========== PROJECT FOLDER VERIFICATION ==========")

for folder in project_folders:
    folder_path = Path(folder)

    status = "AVAILABLE" if folder_path.exists() else "MISSING"

    print(f"{folder}: {status}")


# STEP 2: VERIFY IMPORTANT PROJECT FILES

required_files = [
    "data/raw/India_AQI_Bulletins_Master.csv",
    "data/processed/aqi_four_cities_cleaned.csv",
    "docs/EDA_Findings.txt",
    "docs/Project_Documentation.txt",
    "outputs/analysis/city_wise_aqi_summary.csv",
    "outputs/analysis/aqi_category_distribution.csv",
    "outputs/analysis/city_wise_category_distribution.csv",
    "outputs/analysis/monthly_aqi_trends.csv",
    "outputs/analysis/yearly_aqi_trends.csv",
    "outputs/visualizations/city_wise_average_aqi.png",
    "outputs/visualizations/aqi_category_distribution.png",
    "outputs/visualizations/city_wise_category_comparison.png",
    "outputs/visualizations/monthly_aqi_trend.png",
    "outputs/visualizations/yearly_aqi_trend.png"
]

print("\n========== PROJECT FILE VERIFICATION ==========")

missing_files = []

for file in required_files:

    file_path = Path(file)

    if file_path.exists():
        print(f"AVAILABLE: {file}")
    else:
        print(f"MISSING: {file}")
        missing_files.append(file)


# STEP 3: VERIFY CLEANED DATASET

import pandas as pd

cleaned_path = Path(
    "data/processed/aqi_four_cities_cleaned.csv"
)

cleaned_df = pd.read_csv(cleaned_path)

print("\n========== CLEANED DATASET VERIFICATION ==========")

print("Dataset shape:", cleaned_df.shape)
print("Total records:", len(cleaned_df))

print(
    "Selected cities:",
    sorted(cleaned_df["City Cleaned"].unique())
)


# STEP 4: VERIFY ANALYSIS FILES

analysis_folder = Path("outputs/analysis")

analysis_files = list(analysis_folder.glob("*.csv"))

print("\n========== ANALYSIS FILE VERIFICATION ==========")

print("Total analysis CSV files:", len(analysis_files))

for file in sorted(analysis_files):
    print(file.name)


# STEP 5: VERIFY VISUALIZATION FILES

visualization_folder = Path("outputs/visualizations")

visualization_files = list(
    visualization_folder.glob("*.png")
)

print("\n========== VISUALIZATION FILE VERIFICATION ==========")

print("Total visualization files:", len(visualization_files))

for file in sorted(visualization_files):
    print(file.name)


# STEP 6: FINAL COMPLETION STATUS

all_folders_available = all(
    Path(folder).exists()
    for folder in project_folders
)

all_files_available = len(missing_files) == 0

all_analyses_available = len(analysis_files) == 5

all_visualizations_available = len(visualization_files) == 5

day1_completed = (
    all_folders_available
    and all_files_available
    and all_analyses_available
    and all_visualizations_available
)

print("\n========== FINAL DAY 1 STATUS ==========")

print("All project folders available:", all_folders_available)
print("All required files available:", all_files_available)
print("Five analysis reports available:", all_analyses_available)
print("Five visualizations available:", all_visualizations_available)

print("DAY 1 COMPLETE:", day1_completed)


# STEP 7: SAVE FINAL VERIFICATION REPORT

report_path = Path("docs/Day1_Final_Verification.txt")

with open(report_path, "w", encoding="utf-8") as file:

    file.write("DAY 1 FINAL PROJECT VERIFICATION\n")
    file.write("=" * 50 + "\n\n")

    file.write(f"Dataset records: {len(cleaned_df)}\n")
    file.write(f"Dataset columns: {len(cleaned_df.columns)}\n")

    file.write(
        "Cities: "
        + ", ".join(sorted(cleaned_df["City Cleaned"].unique()))
        + "\n\n"
    )

    file.write(f"Analysis reports: {len(analysis_files)}\n")
    file.write(f"Visualizations: {len(visualization_files)}\n")

    file.write(
        f"Missing required files: {len(missing_files)}\n\n"
    )

    if missing_files:
        file.write("MISSING FILES:\n")

        for missing in missing_files:
            file.write(f"- {missing}\n")

    file.write("\n")

    file.write(
        f"DAY 1 COMPLETION STATUS: {day1_completed}\n"
    )

    file.write("=" * 50 + "\n")

print("\nFinal report saved:", report_path)

if day1_completed:
    print("\nDAY 1 PROJECT VERIFICATION SUCCESSFUL!")
else:
    print("\nDAY 1 VERIFICATION INCOMPLETE - CHECK MISSING ITEMS!")
    
    
    
