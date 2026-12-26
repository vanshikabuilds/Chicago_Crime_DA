import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("reports/cleaned_crime_data.csv")
print("Dataset Loaded Successfully")

print(df.columns.tolist())
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Access the accessor using the exact same lowercase column name: df["date"]
df["Year"] = df["date"].dt.year
df["Month"] = df["date"].dt.month
df["DayOfWeek"] = df["date"].dt.day_name()

#2.Crime trend over years
crime_by_year = df["Year"].value_counts().sort_index()
print("\nCrime count by year:")
print(crime_by_year)

# Interpretation: Is crime rate rising or decreasing?
first_year_count = crime_by_year.iloc[0]
last_year_count = crime_by_year.iloc[-1]

if last_year_count > first_year_count:
    print("\nTrend: Crime rate is INCREASING over the years.")
elif last_year_count < first_year_count:
    print("\nTrend: Crime rate is DECREASING over the years.")
else:
    print("\nTrend: Crime rate has remained STABLE over the years.")

#plotting crime trend
plt.figure(figsize=(10, 6))
plt.plot(crime_by_year.index, crime_by_year.values,marker="o")
plt.title("Total Crimes per Year")
plt.xlabel("Year")
plt.ylabel("Number of Crimes")
plt.grid(True)

plt.savefig(
    "reports/crime_trend_by_year.png",
    bbox_inches="tight"
)

plt.show()
plt.close()

#Crime distribution by category 
crime_counts = df["primary_type"].value_counts()

top_10_crimes = crime_counts.head(10)

print("\nTop 10 crime categories:")
print(top_10_crimes)
crime_distribution = pd.DataFrame({
    "Count": top_10_crimes,
    "Percentage": (top_10_crimes / len(df) * 100)
})

print("\nTop 10 crime categories with percentage:")
print(crime_distribution)

#  Which crime category is most frequent?
print("\nMost frequent crime category:",
    crime_counts.index[0],
    "with",
    crime_counts.iloc[0],
    "cases"
)
#Plot top 10 crime categories

plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_10_crimes.values,
    y=top_10_crimes.index
)

plt.title("Top 10 Crime Categories")
plt.xlabel("Number of Crimes")
plt.ylabel("Crime Category")

plt.savefig(
    "reports/top_10_crime_categories.png",
    bbox_inches="tight"
)

plt.show()
plt.close()


#arrest and crime outcomes

arrest_rate = df["arrest"].mean() * 100
print(df['arrest'].value_counts(dropna=False))
print(
        "\nArrest rate:",
        round(arrest_rate, 2),
        "%"
    )
arrest_rate_by_year=(df.groupby("Year")["arrest"].mean()*100)

print("\n Arrest rate by year:")
print(arrest_rate_by_year)

#Consitency in the arrest rate
max_arrest_rate = arrest_rate_by_year.max()
min_arrest_rate = arrest_rate_by_year.min()

difference = max_arrest_rate - min_arrest_rate

print("Difference between highest and lowest")
print("\nyearly arrest rate:" , difference)


#Heatmap which has crime by month and day of week
day_order = ["Monday","Tuesday","Wednesday",
    "Thursday","Friday","Saturday","Sunday"
]

heatmap_data = pd.crosstab(df["Month"],df["DayOfWeek"]
)

heatmap_data = heatmap_data.reindex(columns=day_order)

plt.figure(figsize=(10, 7))

sns.heatmap(heatmap_data,annot=True,fmt="g"
)

plt.title("Crime Frequency by Month and Day of Week")

plt.xlabel("Day of Week")
plt.ylabel("Month")

plt.tight_layout()

plt.savefig(
    "reports/crime_month_day_heatmap.png" , bbox_inches="tight"
)

plt.show()
plt.close()

#Top 10 Community Areas with highest crime

top_communities = (
        df["community_code"]
        .value_counts()
        .head(10)
    )

print("\nTop 10 community areas:")
print(top_communities)

#Plot top community areas
plt.figure(figsize=(10, 6))

top_communities.plot(kind="bar")

plt.title("Top 10 Community Areas")
plt.xlabel("Community Code")
plt.ylabel("Number of Crimes")

plt.tight_layout()

plt.savefig(
        "reports/top_10_communities.png"
    )
plt.show()
plt.close()

#Month Having Highest Crime Frequency

monthly_crime = df["Month"].value_counts().sort_index()

highest_crime_month = monthly_crime.idxmax()
highest_crime_count = monthly_crime.max()

print(
    f"\nMonth with highest crime frequency: "
    f"{highest_crime_month}"
)

print(
    f"Crime count: {highest_crime_count}"
)
