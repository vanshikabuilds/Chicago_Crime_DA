import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Loading Cleaned Data
df = pd.read_csv("reports/cleaned_crime_data.csv")
print("Dataset loaded successfully!")
print("Rows:", len(df))
print("Columns:", len(df.columns))

#Prepare date column 
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Create date features
df["Year"] = df["date"].dt.year
df["Month"] = df["date"].dt.month
df["DayOfWeek"] = df["date"].dt.day_name()
df["Hour"] = df["date"].dt.hour
print("\nDate features created:")
print(df[["date", "Year", "Month", "DayOfWeek", "Hour"]].head(10))
print("TASK 1: CRIME INTENSITY BY TIME")

# Count crimes for every hour
crimes_by_hour = (df.groupby("Hour").size().reset_index(name="Crime_Count")
)
# Make sure all 24 hours are present
crimes_by_hour = (crimes_by_hour.set_index("Hour").reindex(range(24), fill_value=0)
    .reset_index()
)
print("\nCrime distribution by hour:")
print(crimes_by_hour)
# Plot
plt.figure(figsize=(12, 6))
plt.plot(crimes_by_hour["Hour"],crimes_by_hour["Crime_Count"],
    marker="o"
)
plt.title("Crime Intensity by Hour of Day")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Crimes")
plt.xticks(range(24))
plt.grid(True)
plt.tight_layout()
plt.savefig(
    "reports/crime_intensity_by_hour.png",
    dpi=300,bbox_inches="tight")
plt.show()
plt.close()
# Peak hour
peak_hour = crimes_by_hour.loc[
    crimes_by_hour["Crime_Count"].idxmax()
]
# Lowest hour
lowest_hour = crimes_by_hour.loc[
    crimes_by_hour["Crime_Count"].idxmin()
]

print(
    f"\nPeak crime hour: "
    f"{int(peak_hour['Hour'])}:00 "
    f"with {int(peak_hour['Crime_Count'])} crimes"
)

print(
    f"Lowest crime hour: "
    f"{int(lowest_hour['Hour'])}:00 "
    f"with {int(lowest_hour['Crime_Count'])} crimes"
)

# NumPy statistics
hourly_counts = crimes_by_hour["Crime_Count"].to_numpy()

print("\nHourly crime statistics:")

print("Mean:",round(np.mean(hourly_counts), 2)
)

print("Median:",round(np.median(hourly_counts), 2)
)

print("Standard deviation:",round(np.std(hourly_counts), 2)
)

#Task2-Community Area Clusters

print(" TASK 2: COMMUNITY AREA CLUSTERS ")

# Check community column
if "community_code" not in df.columns:
    print("ERROR: community_code column not found.")
else:

    # Count crimes for each community
    community_crime = (
        df.groupby("community_code")
        .size()
        .reset_index(name="Crime_Count")
        .sort_values(
            "Crime_Count",
            ascending=False
        )
    )

    print("\nCrime count per community area:")
    print(community_crime)

    # Convert counts to NumPy array
    community_counts = (
        community_crime["Crime_Count"]
        .to_numpy()
    )

    # NumPy mean
    mean_community_crime = np.mean(
        community_counts
    )

    print(
        "\nMean crime count per community area:",
        round(mean_community_crime, 2)
    )


#Box plot
    plt.figure(figsize=(10, 6))

    plt.boxplot(
        community_counts,
        vert=True
    )

    plt.title(
        "Box Plot of Crime Counts by Community Area"
    )

    plt.ylabel("Number of Crimes")
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        "reports/community_crime_boxplot.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()

#IQR Outliers
    
    Q1 = np.percentile(
        community_counts,
        25
    )

    Q3 = np.percentile(
        community_counts,
        75
    )

    IQR = Q3 - Q1

    lower_bound = Q1 - (1.5 * IQR)
    upper_bound = Q3 + (1.5 * IQR)

    print("\nIQR Statistics:")
    print("Q1:", Q1)
    print("Q3:", Q3)
    print("IQR:", IQR)
    print("Lower Bound:", lower_bound)
    print("Upper Bound:", upper_bound)

    # Identify outliers
    community_outliers = community_crime[
        (community_crime["Crime_Count"] < lower_bound)
        |
        (community_crime["Crime_Count"] > upper_bound)
    ]

    print("\nCommunity areas identified as outliers:")

    if len(community_outliers) == 0:
        print("No outliers found.")
    else:
        print(community_outliers)

#Task3-Crime Cross correlation

print(" TASK 3: CRIME CROSS-CORRELATION")

numeric_columns = [
    "Year",
    "Month",
    "Hour",
    "arrest",
    "domestic",
    "iucr_code",
    "beat_num",
    "district_code",
    "ward_no",
    "community_code",
    "x_coordinate",
    "y_coordinate",
    "latitude",
    "longitude"
]
# Keep only columns that actually exist
numeric_columns = [
    col
    for col in numeric_columns
    if col in df.columns
]

print("\nNumeric columns used:")
print(numeric_columns)

numeric_df = df[numeric_columns].copy()

# Convert to numeric
for column in numeric_df.columns:
    numeric_df[column] = pd.to_numeric(
        numeric_df[column],
        errors="coerce"
   )
# Correlation
correlation_matrix = numeric_df.corr()

print("\nCorrelation matrix:")
print(correlation_matrix.round(2))


#Correlation Heatmap
plt.figure(figsize=(14, 10))
sns.heatmap(
    correlation_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    linewidths=0.5
)
plt.title("Correlation Matrix of Crime Dataset")
plt.tight_layout()
plt.savefig("reports/crime_correlation_heatmap.png",dpi=300,bbox_inches="tight")
plt.show()
plt.close()

#Strong Correlations
correlation_pairs = (correlation_matrix .where(
        np.triu(np.ones(correlation_matrix.shape),
            k=1
        ).astype(bool)
    ).stack()
    .reset_index()
)
correlation_pairs.columns = [
    "Feature_1",
    "Feature_2",
    "Correlation"
]
correlation_pairs[
    "Absolute_Correlation"
] = correlation_pairs[
    "Correlation"
].abs()

strong_correlations = (
    correlation_pairs
    .sort_values(
        "Absolute_Correlation",
        ascending=False
    )
)

print("\nTop 10 strong correlations:")
print(strong_correlations.head(10)
)



