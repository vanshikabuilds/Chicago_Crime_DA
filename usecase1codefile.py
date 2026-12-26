import sqlite3
import numpy as np
import pandas as pd

#Loading Dataset 
df = pd.read_csv("Capstone_Dataset_Python/chicago_crime_dataset.csv")

print("\nFirst 10 rows:")
print(df.head(10))

print("\nNumber of rows:", df.shape[0])
print("Number of columns:", df.shape[1])

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nDataset information:")
df.info()


# CONVERT DATE INTO DATETIME

df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\nDate data type:")
print(df["date"].dtype)

print("\nFirst 5 dates:")
print(df["date"].head())


# IDENTIFY MISSING VALUES


print("\nMissing values in each column:")
print(df.isnull().sum())


# HANDLE MISSING VALUES

df["location_desc"] = df["location_desc"].fillna("UNKNOWN")
df["ward_no"] = df["ward_no"].fillna(-1)
df["community_code"] = df["community_code"].fillna(-1)

print("\nMissing values after handling key fields:")
print(df.isnull().sum())

# 5STANDARDIZE CATEGORICAL FIELDS


categorical_columns = [
    "block",
    "primary_type",
    "description",
    "location_desc",
    "fbi_code"
]

for col in categorical_columns:
    df[col] = df[col].astype(str).str.strip().str.upper()

print("\nCategorical fields standardized:")

for col in categorical_columns:
    print(col, ":", df[col].head().tolist())



# 6. HANDLE MISSING GEOGRAPHIC VALUES


df["x_coordinate"] = df["x_coordinate"].fillna(
    df["x_coordinate"].median()
)

df["y_coordinate"] = df["y_coordinate"].fillna(
    df["y_coordinate"].median()
)

df["latitude"] = df["latitude"].fillna(
    df["latitude"].median()
)

df["longitude"] = df["longitude"].fillna(
    df["longitude"].median()
)

df["location"] = df["location"].fillna("UNKNOWN")

print("\nMissing values after handling all key fields:")
print(df.isnull().sum())


# 7. GENERATE NEW FEATURES
if "year" in df.columns:
    df.rename(columns={"year": "Original_Year"}, inplace=True)

df["Year"] = df["date"].dt.year
df["Month"] = df["date"].dt.month
df["DayOfWeek"] = df["date"].dt.day_name()

print("\nNew features generated:")

print(df[
        ["date", "Year", "Month", "DayOfWeek"]
    ].head(10))


# CALCULATE MISSING VALUES PERCENTAGE USING NUMPY

missing_counts = np.array(df.isnull().sum())

total_rows = df.shape[0]

missing_percentage = (
    missing_counts / total_rows
) * 100

print("\nMissing values percentage for each column:")

for col, count, percentage in zip(
    df.columns,
    missing_counts,
    missing_percentage
):
    print(
        col,
        ":",
        count,
        "missing,",
        round(percentage, 2),
        "%"
    )

# IDENTIFY AND DROP COLUMNS WITH MORE THAN 50% MISSING

columns_to_drop = df.columns[
    missing_percentage > 50
]

print("\nColumns with more than 50% missing values:")
print(columns_to_drop.tolist())

if len(columns_to_drop) > 0:

    df.drop(
        columns=columns_to_drop,
        inplace=True
    )

    print("\nColumns with more than 50% missing values dropped.")

else:

    print("\nNo columns have more than 50% missing values.")


#  COUNT UNIQUE CRIME TYPES

unique_crime_types = df["primary_type"].nunique()
print("\nNumber of unique crime types:")
print(unique_crime_types)

print("\nUnique crime types:")
print(df["primary_type"].unique())

# CHECK DATE ANOMALIES
print("\nNumber of missing dates after conversion:")
print(df["date"].isnull().sum())

print("\nEarliest crime date:")
print(df["date"].min())

print("\nLatest crime date:")
print(df["date"].max())


# Check future dates

today = pd.Timestamp.today()
future_dates = df[
    df["date"] > today
]
print("\nNumber of future dates:")
print(len(future_dates))

# CHECK GEOGRAPHIC OUTLIERS

print("\nLatitude statistics:")
print(df["latitude"].describe())

print("\nLongitude statistics:")
print(df["longitude"].describe())


invalid_latitude = df[
    (df["latitude"] < -90) |
    (df["latitude"] > 90)
]

invalid_longitude = df[
    (df["longitude"] < -180) |
    (df["longitude"] > 180)
]

print("\nInvalid latitude values:")
print(len(invalid_latitude))

print("\nInvalid longitude values:")
print(len(invalid_longitude))


print("\nLatitude range:")
print(
    df["latitude"].min(),
    "to",
    df["latitude"].max()
)

print("\nLongitude range:")
print(
    df["longitude"].min(),
    "to",
    df["longitude"].max()
)

# Saving Cleaned Data in the Form of CSV

df.to_csv(
    "reports/cleaned_crime_data.csv",
    index=False
)

print("\nCleaned data saved successfully.")


#Connectig it to the sqlite
conn = sqlite3.connect("chicago_crime.db")

crime_df = pd.read_csv("reports/cleaned_crime_data.csv")

crime_df.to_sql("chicago_crime", conn, if_exists="replace", index=False)

print("\n chicago_crime table created.")

# Verify the number of records
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM chicago_crime")
count = cursor.fetchone()[0]

print("Total records in database:", count)

# Closing the SQLite Connection
conn.close()


