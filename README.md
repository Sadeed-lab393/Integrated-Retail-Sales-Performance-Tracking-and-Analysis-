# Integrated Retail Sales Performance Tracking and Analysis System

This project is an end-to-end retail analytics system that cleans transaction data, generates exploratory insights, trains machine learning models, calculates customer lifetime value, and prepares outputs for a Power BI or Tableau dashboard.

## Modules

1. **Data Preprocessing**
   - Loads retail transaction data from CSV.
   - Handles missing values, duplicates, invalid numeric values, and date formatting.
   - Creates `Total_Sales`, `Age_Group`, `Year`, `Month`, `Quarter`, `Day_Of_Week`, and `Year_Month`.
   - Exports clean data and dashboard-ready aggregated tables.

2. **Exploratory Data Analysis**
   - Creates charts for monthly trends, category sales, top products, transaction distributions, correlations, and weekday performance.

3. **Machine Learning**
   - Sales forecasting with Linear Regression and Random Forest.
   - Customer segmentation with K-Means clustering.
   - Customer lifetime value calculation.
   - Evaluation using RMSE, R2, and silhouette score.

4. **Dashboard Guidance**
   - Step-by-step Power BI dashboard design instructions are available in `reports/powerbi_dashboard_guide.md`.

5. **Documentation**
   - A professional project report is available in `reports/project_report.md`.

## Folder Structure

```text
Integrated Retail Sales Performance Tracking and Analysis System/
├── data/
│   ├── raw/
│   │   └── retail_sales_sample.csv
│   ├── processed/
│   │   └── retail_sales_clean.csv
│   └── aggregated/
│       ├── customer_segments_clv.csv
│       ├── monthly_modeling_dataset.csv
│       ├── sales_by_age_group.csv
│       ├── sales_by_category.csv
│       ├── sales_by_customer.csv
│       ├── sales_by_gender.csv
│       ├── sales_by_month.csv
│       ├── sales_forecast_predictions.csv
│       └── segment_summary.csv
├── outputs/
│   ├── figures/
│   └── models/
├── reports/
│   ├── powerbi_dashboard_guide.md
│   └── project_report.md
├── src/
│   ├── data/
│   │   └── preprocessing.py
│   ├── eda/
│   │   └── eda.py
│   ├── models/
│   │   ├── customer_segmentation.py
│   │   └── sales_forecasting.py
│   └── config.py
├── main.py
└── requirements.txt
```

## Setup

Create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run the Project

```powershell
python main.py
```

The run creates:

- Cleaned data in `data/processed/retail_sales_clean.csv`
- Aggregated tables in `data/aggregated/`
- EDA charts in `outputs/figures/`
- Trained models in `outputs/models/`

## Using Your Own Dataset

Replace `data/raw/retail_sales_sample.csv` with your dataset or update `RAW_DATA_PATH` in `src/config.py`.

Required columns:

- `Transaction_ID`
- `Date`
- `Customer_ID`
- `Gender`
- `Age`
- `Product_Category`
- `Product`
- `Quantity`
- `Price_Per_Unit`

## Dashboard Files to Load

For Power BI, import these CSV files:

- `data/processed/retail_sales_clean.csv`
- `data/aggregated/sales_by_category.csv`
- `data/aggregated/sales_by_month.csv`
- `data/aggregated/customer_segments_clv.csv`
- `data/aggregated/segment_summary.csv`
- `data/aggregated/sales_forecast_predictions.csv`

