# 🚲 CitiBike Urban Mobility Analytics

End-to-end data analytics and forecasting project analyzing over **1 million CitiBike ride records** — uncovering demand patterns, station-level congestion, and revenue trends, and forecasting future ridership with confidence intervals.

---

## 📌 Overview

This project takes raw CitiBike trip data through a full analytics pipeline — from ETL and exploratory analysis to clustering, revenue modeling, and time-series forecasting — culminating in an interactive 5-page Power BI dashboard.

## ✨ Key Features

- 📈 **Demand & Congestion Analysis** — Identifies peak usage windows and high-traffic stations
- 🧭 **Station Clustering (K-Means)** — Groups stations by usage behavior to reveal mobility patterns
- ⏱️ **Trip Duration Insights** — Analyzes ride length distributions across user segments
- 💰 **Revenue Estimation** — Models estimated revenue by user type (member vs. casual rider)
- 🔮 **Time-Series Forecasting** — Uses Prophet to forecast future demand with confidence intervals
- 📊 **Interactive Dashboard** — 5-page Power BI dashboard for exploring the results visually

## 🧩 Tech Stack

| Category | Tools |
|---|---|
| Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | scikit-learn (K-Means clustering) |
| Forecasting | Prophet |
| Analytics | SQL-style querying |
| Pipeline | Custom ETL scripts |
| Visualization | Power BI |

## 📁 Project Structure

```
citibike-demand-forecasting-analytics/
├── etl/            # Data extraction, cleaning, and transformation scripts
├── eda/            # Exploratory data analysis
├── notebooks/       # Jupyter notebooks (modeling, clustering, forecasting)
├── visuals/         # Charts, exported visuals, and dashboard assets
├── requirements.txt
└── README.md
```

## 📊 Dataset

This project uses [CitiBike's public trip data](https://citibikenyc.com/system-data) (~1M+ ride records). The raw dataset is not included in this repo due to its size — download it directly from CitiBike's system data page to reproduce the pipeline.

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- Power BI Desktop (optional, for viewing the dashboard)

### Installation

```bash
# Clone the repository
git clone https://github.com/Sanvi09Kulkarni/citibike-demand-forecasting-analytics.git
cd citibike-demand-forecasting-analytics

# Install dependencies
pip install -r requirements.txt
```

### Running the Pipeline

1. Download the CitiBike trip data and place it in a `data/` folder.
2. Run the ETL scripts in `etl/` to clean and transform the raw data.
3. Explore the analysis in the notebooks under `notebooks/`.
4. Open the Power BI dashboard in `visuals/` to explore results interactively.

## 📈 Results

- Segmented station demand using K-Means clustering to reveal distinct usage zones
- Forecasted future ride demand with Prophet, including confidence intervals for planning
- Estimated revenue splits across member and casual riders based on trip patterns

## 📄 License

This project is open source and available for learning and personal use.

---

<p align="center">Built with 🚲 by <a href="https://github.com/Sanvi09Kulkarni">Sanvi Kulkarni</a></p>
