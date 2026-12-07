
import pandas as pd

# Step 1: Load original dataset
df = pd.read_csv(
    "data/raw/India_AQI_Bulletins_Master.csv",
    low_memory=False
)

# Step 2: Select No. Stations column
stations = df["No. Stations"].astype("string")

# Step 3: Identify irregular values
irregular = stations.notna() & ~stations.str.fullmatch(
    r"\d+", na=False
)

# Step 4: Extract leading numeric values
cleaned = stations.str.extract(
    r"^\s*\(?\s*(\d+)"
)[0]

# Step 5: Convert extracted values into numbers
numeric_stations = pd.to_numeric(
    cleaned,
    errors="coerce"
)

# Step 6: Display missing values
print("Original missing values:", stations.isna().sum())
print("After conversion missing values:", numeric_stations.isna().sum())

# Step 7: Display irregular original values
print("\nOriginal irregular values:")
print(stations[irregular].value_counts().to_string())

# Step 8: Display converted values
print("\nConverted irregular values:")
result = pd.DataFrame({
    "Original": stations[irregular],
    "Converted": numeric_stations[irregular]
})

print(result.to_string(index=False))

# Step 9: Display total records
print("\nTotal irregular records:", irregular.sum())
print("Total dataset records:", len(df))

print("\nUnique original station values:")
print(stations[irregular].unique())

print("\nRecords with missing station count:")
print(df[df["No. Stations"].isna()][
    ["date", "City", "Air Quality", "Index Value"]
].head(10).to_string(index=False))