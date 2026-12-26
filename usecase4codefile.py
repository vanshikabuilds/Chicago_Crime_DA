import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

#Database connection

DATABASE_FILE = "chicago_crime.db"

os.makedirs("reports", exist_ok=True)

conn = sqlite3.connect(DATABASE_FILE)

cursor = conn.cursor()

print("SQLite database connected successfully!")

#Load Cleaned Data

df = pd.read_csv(
    "reports/cleaned_crime_data.csv"
)

print("\nCleaned data loaded successfully!")
print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nColumn names:")
print(df.columns.tolist())

#Prepare Data
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)


# Prepare Arrest column

df["arrest"] = (
    df["arrest"]
    .astype(str)
    .str.strip()
    .str.upper()
    .map({
        "TRUE": 1,
        "FALSE": 0,
        "YES": 1,
        "NO": 0,
        "1": 1,
        "0": 0
    })
)


#Create main crime table

df.to_sql(
    "chicago_crime",
    conn,
    if_exists="replace",
    index=False
)

print("\nCrime table created and populated successfully!")

#Veriy Record Count

cursor.execute(
    "SELECT COUNT(*) FROM chicago_crime"
)

count = cursor.fetchone()[0]

print(
    "Total records in crime table:",
    count
)

#Yearly Sample Table
cursor.execute(
    "DROP TABLE IF EXISTS crime_yearly_summary"
)

cursor.execute("""
CREATE TABLE crime_yearly_summary (
    Year INTEGER PRIMARY KEY,
    Crime_Count INTEGER
)
""")

cursor.execute("""
INSERT INTO crime_yearly_summary
SELECT
    Year,
    COUNT(*) AS Crime_Count
FROM chicago_crime
WHERE Year IS NOT NULL
GROUP BY Year
ORDER BY Year
""")

conn.commit()

print("\nYearly summary table created.")

#Crime Category Summary Table
cursor.execute(
    "DROP TABLE IF EXISTS crime_category_summary"
)

cursor.execute("""
CREATE TABLE crime_category_summary (
    Crime_Category TEXT PRIMARY KEY,
    Crime_Count INTEGER,
    Percentage REAL
)
""")

cursor.execute("""
INSERT INTO crime_category_summary
SELECT
    primary_type,
    COUNT(*) AS Crime_Count,
    ROUND(
        COUNT(*) * 100.0 /
        (
            SELECT COUNT(*)
            FROM chicago_crime
            WHERE primary_type IS NOT NULL
        ),
        2
    ) AS Percentage
FROM chicago_crime
WHERE primary_type IS NOT NULL
GROUP BY primary_type
ORDER BY Crime_Count DESC
""")

conn.commit()

print("Crime category summary table created.")

#Arrest Summary Table
cursor.execute(
    "DROP TABLE IF EXISTS arrest_yearly_summary"
)

cursor.execute("""
CREATE TABLE arrest_yearly_summary (
    Year INTEGER PRIMARY KEY,
    Arrest_Count INTEGER
)
""")

cursor.execute("""
INSERT INTO arrest_yearly_summary
SELECT
    Year,
    SUM(
        CASE
            WHEN Arrest = 1 THEN 1
            ELSE 0
        END
    ) AS Arrest_Count
FROM chicago_crime
WHERE Year IS NOT NULL
GROUP BY Year
ORDER BY Year
""")

conn.commit()

print("Arrest summary table created.")

#Required SQL Query-Crime Count Per Year
crime_count_per_year = pd.read_sql_query("""
SELECT
    Year,
    COUNT(*) AS Crime_Count
FROM chicago_crime
WHERE Year IS NOT NULL
GROUP BY Year
ORDER BY Year
""", conn)

print("\n========== CRIME COUNT PER YEAR ==========")
print(crime_count_per_year)

#Required SQL Query-Top 5 Crimes

top_5_crimes = pd.read_sql_query("""
SELECT
    primary_type AS Crime_Type,
    COUNT(*) AS Crime_Count,
    ROUND(
        COUNT(*) * 100.0 /
        (
            SELECT COUNT(*)
            FROM chicago_crime
            WHERE primary_type IS NOT NULL
        ),
        2
    ) AS Percentage
FROM chicago_crime
WHERE primary_type IS NOT NULL
GROUP BY primary_type
ORDER BY Crime_Count DESC
LIMIT 5
""", conn)

print("\n========== TOP 5 CRIME TYPES ==========")
print(top_5_crimes)


#Required SQL Query-arrest count per year
arrest_count_per_year = pd.read_sql_query("""
SELECT
    Year,
    SUM(
        CASE
            WHEN Arrest = 1 THEN 1
            ELSE 0
        END
    ) AS Arrest_Count
FROM chicago_crime
WHERE Year IS NOT NULL
GROUP BY Year
ORDER BY Year
""", conn)

print("\n========== ARREST COUNT PER YEAR ==========")
print(arrest_count_per_year)



# Create view-vw_crime_yearly
cursor.execute(
    "DROP VIEW IF EXISTS vw_crime_yearly"
)
cursor.execute("""
CREATE VIEW vw_crime_yearly AS
SELECT
    Year,
    COUNT(*) AS Crime_Count,
    SUM(
        CASE
            WHEN Arrest = 1 THEN 1
            ELSE 0
        END
    ) AS Arrest_Count
FROM chicago_crime
WHERE Year IS NOT NULL
GROUP BY Year
ORDER BY Year
""")

#Create view-vw_vw_crime_by_category
cursor.execute(
    "DROP VIEW IF EXISTS vw_crime_by_category"
)
cursor.execute("""
CREATE VIEW vw_crime_by_category AS
SELECT
    primary_type AS Crime_Category,
    COUNT(*) AS Crime_Count,
    ROUND(
        COUNT(*) * 100.0 /
        (
            SELECT COUNT(*)
            FROM chicago_crime
            WHERE primary_type IS NOT NULL
        ),
        2
    ) AS Percentage
FROM chicago_crime
WHERE primary_type IS NOT NULL
GROUP BY primary_type
ORDER BY Crime_Count DESC
""")
conn.commit()
print("\nViews created successfully!")


#Pandas Integration=

yearly_view_df = pd.read_sql_query(
    "SELECT * FROM vw_crime_yearly",
    conn
)

category_view_df = pd.read_sql_query(
    "SELECT * FROM vw_crime_by_category",
    conn
)

print("\n========== YEARLY VIEW ==========")
print(yearly_view_df)

print("\n========== CATEGORY VIEW ==========")
print(category_view_df.head(10))


#Visualization Folder

os.makedirs(
    "reports/plots",
    exist_ok=True
)

#Visualization-Crime Count Per year
plt.figure(figsize=(10, 6))

sns.lineplot(
    data=yearly_view_df,
    x="Year",
    y="Crime_Count",
    marker="o"
)

plt.title("Crime Count Per Year - SQLite")
plt.xlabel("Year")
plt.ylabel("Crime Count")
plt.grid(True)

plt.savefig(
    "reports/plots/sqlite_crime_by_year.png",
    bbox_inches="tight"
)

plt.show()
plt.close()

#Visualization-Top 5 Crime Types
top_5_df = category_view_df.head(5)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=top_5_df,
    x="Crime_Count",
    y="Crime_Category"
)

plt.title("Top 5 Crime Types - SQLite")
plt.xlabel("Crime Count")
plt.ylabel("Crime Type")

plt.savefig(
    "reports/plots/sqlite_top5_crimes.png",
    bbox_inches="tight"
)

plt.show()
plt.close()


#Display Sample Data

sample_df = pd.read_sql_query(
    "SELECT * FROM chicago_crime LIMIT 5",
    conn
)

print("\n=======SAMPLE DATA ==========")
print(sample_df)

#Metadata Table
cursor.execute(
    "DROP TABLE IF EXISTS data_metadata"
)
cursor.execute("""
CREATE TABLE data_metadata (
    Metadata_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Table_Name TEXT,
    Column_Name TEXT,
    Data_Type TEXT,
    Description TEXT
)
""")
metadata = [
    (
        "chicago_crime",
        "id",
        "INTEGER",
        "Unique identifier for the crime record"
    ),
    (
        "chicago_crime",
        "case_number",
        "TEXT",
        "Chicago Police Department case number"
    ),
    (
        "chicago_crime",
        "Date",
        "DATETIME",
        "Date and time of reported crime"
    ),
    (
        "chicago_crime",
        "block",
        "TEXT",
        "Block where the crime occurred"
    ),
    (
        "chicago_crime",
        "iucr_code",
        "TEXT",
        "Illinois Uniform Crime Reporting code"
    ),
    (
        "chicago_crime",
        "primary_type",
        "TEXT",
        "Primary crime category"
    ),
    (
        "chicago_crime",
        "description",
        "TEXT",
        "Detailed description of the crime"
    ),
    (
        "chicago_crime",
        "location_desc",
        "TEXT",
        "Description of crime location"
    ),
    (
        "chicago_crime",
        "Arrest",
        "INTEGER",
        "1 for arrest and 0 for no arrest"
    ),
    (
        "chicago_crime",
        "Domestic",
        "INTEGER",
        "Indicates whether the crime was domestic"
    ),
    (
        "chicago_crime",
        "Year",
        "INTEGER",
        "Year extracted from Date"
    ),
    (
        "chicago_crime",
        "Month",
        "INTEGER",
        "Month extracted from Date"
    ),
    (
        "chicago_crime",
        "DayOfWeek",
        "TEXT",
        "Day of week extracted from Date"
    ),
    (
        "chicago_crime",
        "community_code",
        "INTEGER",
        "Chicago community area"
    ),
    (
        "chicago_crime",
        "fbi_code",
        "TEXT",
        "FBI crime classification code"
    ),
    (
        "chicago_crime",
        "latitude",
        "REAL",
        "Latitude of crime location"
    ),
    (
        "chicago_crime",
        "longitude",
        "REAL",
        "Longitude of crime location"
    )
]


cursor.executemany("""
INSERT INTO data_metadata
(
    Table_Name,
    Column_Name,
    Data_Type,
    Description
)
VALUES (?, ?, ?, ?)
""", metadata)

conn.commit()


#Display MetaData
metadata_df = pd.read_sql_query("""
SELECT *
FROM data_metadata
""", conn)

print("\n========== METADATA ==========")
print(metadata_df)


#verify Database Table and Views

tables_df = pd.read_sql_query("""
SELECT name
FROM sqlite_master
WHERE type IN ('table', 'view')
ORDER BY type, name
""", conn)

print("\n========== DATABASE TABLES AND VIEWS ==========")
print(tables_df)


#Close Database

conn.close()

print("\n==========================================")
print("USE CASE 4 COMPLETED SUCCESSFULLY")
print("==========================================")
