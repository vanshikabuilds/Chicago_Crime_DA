Chicago Crime Data Analysis
Project Overview

This project analyzes 2,000 Chicago crime records using Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite, and Flask.

Use Cases
Use Case 1 – Data Loading & Cleaning
Loaded and cleaned the Chicago crime dataset.
Handled missing values and standardized categorical data.
Created Year, Month, and DayOfWeek.
Identified 16 unique crime types.
Stored cleaned data in SQLite.

Use Case 2 – Exploratory Analysis
Analyzed crime trends by year.
Identified the top crime categories.
Calculated arrest rates.
Analyzed crime by month and day.
Identified top community areas.

Use Case 3 – Advanced Analysis
Analyzed crime intensity by hour.
Identified community-area outliers using IQR.
Created a correlation matrix using numeric features.

Use Case 4 – SQLite Reporting & Integration
Created summary tables and database views.
Generated crime counts by year.
Identified top 5 crime categories and percentages.
Calculated yearly arrest counts.
Integrated SQLite data with Pandas.
Created visualizations from database results.
Flask Web Application
Created a Flask dashboard.
Implemented CRUD operations for crime records.
Added analytical APIs for yearly, monthly, hourly, category, arrest, and community-area analysis.

Key Findings
THEFT is the most frequent crime category.
Overall arrest rate is 29.8%.
Peak crime hour is 6:00 PM.
Community area 56 has the highest crime count among the identified areas.
Dataset covers 2015–2023.
No invalid latitude or longitude values were detected.
Technologies Used

Python | Pandas | NumPy | Matplotlib | Seaborn | SQLite | Flask

Project Structure
Chicago_Crime_Project/
│
├── Capstone_Dataset_Python/
├── reports/
│   ├── cleaned_crime_data.csv
│   └── plots/
├── usecase1codefile.py
├── usecase2codefile.py
├── usecase3codefile.py
     usecase4codefile.py

├── app.py
└── chicago_crime.db