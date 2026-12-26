# Chicago Crime Analysis & Dashboard

A data analytics project that explores crime patterns in Chicago using Python, Pandas, SQLite, and Flask. It includes data cleaning, exploratory data analysis (EDA), visual reports, and an interactive dashboard with CRUD operations.

## Project Overview

The project analyzes reported crime records to understand yearly trends, frequently reported crime categories, geographic distribution, arrest patterns, and crime intensity by hour.

## Key Features

- Clean and standardize crime data, including missing values and date fields.
- Analyze yearly trends, top crime categories, and community-level distribution.
- Visualize hourly crime intensity and month-wise patterns.
- Store crime records and summary tables in SQLite.
- Explore and manage crime records through a Flask dashboard and REST API.
- Generate charts and reports for individual use cases.

## Tech Stack

| Area | Technologies |
|---|---|
| Data processing | Python, Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Database | SQLite, SQL |
| Backend | Flask, REST API |
| Frontend | HTML, CSS, JavaScript |

## Project Structure

```text
Chicago_Crime_Project/
├── app.py
├── usecase1codefile.py
├── usecase2codefile.py
├── usecase3codefile.py
├── usecase4codefile.py
├── chicago_crime.db
├── Capstone_dataset_python/
│   ├── chicago_crime_dataset.csv
│   └── ... supporting CSV files
├── templates/
│   └── dashboard.html
├── static/
│   ├── css/
│   ├── js/
│   └── plots/
├── reports/
└── output/
```

## Analysis Workflow

1. **Data preparation:** Inspect the dataset, handle missing values, standardize categories, and export cleaned records.
2. **Exploratory analysis:** Compare yearly crime counts, crime categories, communities, and arrest patterns.
3. **Time-based analysis:** Examine hourly intensity and calendar-based patterns.
4. **Database and dashboard:** Load cleaned records into SQLite, create summary tables, and manage records through Flask.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Vanshika_Chicago_Crime_Project.git
cd Vanshika_Chicago_Crime_Project/Chicago_Crime_Project
```

### 2. Install dependencies

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

```bash
pip install flask pandas numpy matplotlib seaborn
```

### 3. Launch the dashboard

The project includes `chicago_crime.db`. From the project directory, run:

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

### 4. Run the analysis

Run the use-case scripts in order. Before running the first script, update its CSV path to match the included `Capstone_dataset_python` directory. The scripts use `reports/` for cleaned data and generated plots.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/crimes/<crime_id>` | Retrieve a crime record |
| POST | `/api/crimes` | Create a crime record |

## Dashboard & Reports

The `output/` directory contains dashboard screenshots, CRUD operation screenshots, charts, and PDF reports for the four use cases. The `reports/` directory contains cleaned data and analysis plots.

## Author

**Vanshika Agrawal**  
Data Science | Python | Backend Development
