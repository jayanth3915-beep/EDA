# Retail Sales Data — Data Cleaning & Exploratory Data Analysis (EDA)

## Project Overview

This project performs **end-to-end data analysis** on a retail sales dataset as part of the **OIBSIP (Oasis Infobyte Internship Program)**. It is divided into two major phases:

1. **Phase 1 — Data Cleaning**: A modular pipeline to detect and fix data quality issues (missing values, duplicates, inconsistent formatting, and outliers).
2. **Phase 2 — Exploratory Data Analysis (EDA)**: Comprehensive analysis of cleaned data to uncover sales patterns, customer demographics, and product performance, supported by 12 publication-quality visualizations and actionable business recommendations.

---

## Dataset

| Property | Details |
|----------|---------|
| **Source** | `retail_sales_dataset.csv` |
| **Records** | 1,000 transactions |
| **Time Period** | January 2023 – January 2024 |
| **Columns** | Transaction ID, Date, Customer ID, Gender, Age, Product Category, Quantity, Price per Unit, Total Amount |
| **Categories** | Electronics, Clothing, Beauty |
| **Customers** | 1,000 unique customers |

---

## Project Structure

```
data_cleaning_project/
├── data/
│   └── retail_sales_dataset.csv        # Raw dataset (1,000 rows × 9 cols)
├── scripts/
│   ├── utils.py                        # Shared utility functions
│   ├── 01_data_exploration.py          # Step 1: Understand raw data
│   ├── 02_handle_missing_values.py     # Step 2: Handle NaN/NULL values
│   ├── 03_remove_duplicates.py         # Step 3: Remove duplicate records
│   ├── 04_standardization.py           # Step 4: Format consistency
│   ├── 05_outlier_detection.py         # Step 5: Identify & handle outliers
│   ├── main_pipeline.py               # Automated cleaning pipeline
│   ├── 99_demo_showcases.py            # Demo showcases
│   └── eda_retail_sales.py             # ** EDA analysis script **
├── output/
│   ├── cleaned.csv                     # Cleaned dataset
│   └── eda_charts/                     # 12 EDA visualization charts
│       ├── 01_distributions.png
│       ├── 02_monthly_sales_trend.png
│       ├── 03_product_category_analysis.png
│       ├── 04_gender_analysis.png
│       ├── 05_age_group_analysis.png
│       ├── 06_day_of_week_patterns.png
│       ├── 07_correlation_heatmap.png
│       ├── 08_category_boxplots.png
│       ├── 09_quarterly_revenue_stacked.png
│       ├── 10_age_vs_spending_scatter.png
│       ├── 11_top_customers.png
│       └── 12_age_category_heatmap.png
├── requirements.txt                    # Python dependencies
├── README.md                           # Full documentation
├── PROJECT_SUMMARY.md                  # This file
├── QUICKSTART.md                       # Quick start guide
├── QUICK_REFERENCE.md                  # Quick reference card
├── GETTING_STARTED.md                  # Detailed getting started guide
├── START_HERE.txt                      # Entry point instructions
└── create_sample_data.py              # Sample data generator
```

---

## Phase 1: Data Cleaning

### Objective

Build a modular, reusable pipeline to systematically clean raw retail sales data and prepare it for analysis.

### Pipeline Steps

| Step | Script | What It Does |
|------|--------|--------------|
| **1. Data Exploration** | `01_data_exploration.py` | Inspect shape, types, missing values, duplicates, and statistical summaries |
| **2. Missing Values** | `02_handle_missing_values.py` | 5 strategies: removal, mean/median/mode imputation, forward fill |
| **3. Duplicates** | `03_remove_duplicates.py` | Detect complete/partial duplicates, keep first/last, NULL-aware dedup |
| **4. Standardization** | `04_standardization.py` | Text casing, whitespace trimming, date formatting, column name normalization |
| **5. Outlier Detection** | `05_outlier_detection.py` | IQR, Z-Score, Modified Z-Score methods with remove/cap/flag strategies |
| **Full Pipeline** | `main_pipeline.py` | Runs all 5 steps in sequence, outputs `cleaned.csv` |

### How to Run

```bash
cd data_cleaning_project/scripts

# Run individual steps
python 01_data_exploration.py ../data/retail_sales_dataset.csv
python 02_handle_missing_values.py ../data/retail_sales_dataset.csv ../output/step2.csv

# Or run full pipeline
python main_pipeline.py ../data/retail_sales_dataset.csv ../output/cleaned.csv
```

### Data Quality Issues Found & Fixed

| Issue | Column | Count | Resolution |
|-------|--------|-------|------------|
| Missing values | Gender | 2 | Filled with mode ("Female") |
| Inconsistent formats | Various | -- | Standardized via pipeline |
| Potential outliers | Total Amount | -- | Flagged via IQR/Z-Score |

---

## Phase 2: Exploratory Data Analysis (EDA)

### Objective

Uncover patterns, trends, and insights from the retail sales data to help the business make informed decisions.

### Script

**`scripts/eda_retail_sales.py`** — A single comprehensive script that performs all EDA steps and generates 12 charts.

### How to Run

```bash
cd data_cleaning_project/scripts
python eda_retail_sales.py
```

All charts are saved to `output/eda_charts/`.

---

### 2.1 Descriptive Statistics

| Metric | Age | Quantity | Price per Unit | Total Amount |
|--------|-----|----------|----------------|--------------|
| **Mean** | 41.39 | 2.51 | $179.89 | $456.00 |
| **Median** | 42.00 | 3.00 | $50.00 | $135.00 |
| **Mode** | 43 | 4 | $50 | $50 |
| **Std Dev** | 13.68 | 1.13 | $189.68 | $560.00 |
| **Skewness** | -0.049 | -0.014 | 0.736 | 1.376 |

**Key Observation:** Total Amount is heavily right-skewed (1.376) — a small number of high-value transactions pull the mean ($456) far above the median ($135).

---

### 2.2 Time Series Analysis

- **Peak revenue month:** May 2023 ($53,150) — spring/summer shopping season
- **Lowest full month:** October 2023 (~$23,500) — seasonal dip
- **Holiday lift:** Strong Nov–Dec 2023 performance
- Revenue and transaction volume generally move together
- Notable dips in March and September before recovery

---

### 2.3 Product Category Analysis

| Category | Total Revenue | Avg Order Value | Transactions |
|----------|--------------|-----------------|--------------|
| **Electronics** | $156,905 | $458.78 | 342 |
| **Clothing** | $156,240 | $445.13 | 351 |
| **Beauty** | $142,855 | $465.32 | 307 |

- Electronics leads revenue despite fewer transactions — driven by higher unit prices
- Clothing has the most transactions — high customer demand
- Beauty has highest avg order value but fewest transactions — volume opportunity

---

### 2.4 Customer Demographics Analysis

**Gender:**
- Nearly balanced: Female 51.1% vs Male 48.9%
- Female customers contribute slightly more total revenue
- Cross-category spending is remarkably similar between genders

**Age Groups:**
- 46–55 age group generates the highest total revenue ($100,690)
- Distribution is fairly even across all age groups (18–64)
- Age has negligible correlation with spending behavior

**Top Segments (Avg Spend by Age Group x Category):**
- 26–35 x Clothing: $540 (highest)
- 36–45 x Beauty: $526
- 56–64 x Electronics: $507

---

### 2.5 Correlation Analysis

| Variable Pair | Correlation (r) | Interpretation |
|---------------|-----------------|----------------|
| Price per Unit → Total Amount | **0.85** | Strong positive — primary revenue driver |
| Quantity → Total Amount | **0.37** | Moderate positive |
| Age → Total Amount | **-0.06** | Negligible — age doesn't predict spending |
| Age → Quantity | **-0.02** | Negligible |

---

### 2.6 Visualizations Generated (12 Charts)

| # | Chart | Analysis Type | File |
|---|-------|---------------|------|
| 1 | Distribution histograms with KDE | Descriptive Statistics | `01_distributions.png` |
| 2 | Monthly revenue & transaction trend | Time Series | `02_monthly_sales_trend.png` |
| 3 | Product category breakdown (3 panels) | Product Analysis | `03_product_category_analysis.png` |
| 4 | Gender demographics & spending | Customer Analysis | `04_gender_analysis.png` |
| 5 | Age group analysis (3 panels) | Customer Analysis | `05_age_group_analysis.png` |
| 6 | Day-of-week sales patterns | Time Series | `06_day_of_week_patterns.png` |
| 7 | Correlation heatmap | Statistical Analysis | `07_correlation_heatmap.png` |
| 8 | Box + violin plots by category | Distribution Analysis | `08_category_boxplots.png` |
| 9 | Quarterly stacked revenue bars | Time Series | `09_quarterly_revenue_stacked.png` |
| 10 | Age vs. spending scatter + trend | Relationship Analysis | `10_age_vs_spending_scatter.png` |
| 11 | Top 10 customers by revenue | Customer Analysis | `11_top_customers.png` |
| 12 | Age group x category heatmap | Cross-tabulation | `12_age_category_heatmap.png` |

---

## Key Findings

| Metric | Value |
|--------|-------|
| **Total Revenue** | $456,000 |
| **Average Basket Size** | $456.00 |
| **Total Transactions** | 1,000 |
| **Unique Customers** | 1,000 |
| **Best Month** | May 2023 ($53,150) |
| **Worst Full Month** | October 2023 (~$23,500) |
| **Top Category (Revenue)** | Electronics ($156,905) |
| **Top Age Group (Revenue)** | 46–55 ($100,690) |
| **Higher-Spending Gender** | Female (slight edge) |
| **Best Day of Week** | Saturday |
| **#1 Revenue Driver** | Price per Unit (r=0.85) |

---

## Actionable Recommendations

### 1. Product Strategy
- **Electronics**: Highest revenue per transaction — upsell accessories, warranties, and bundles
- **Clothing**: Most transactions — expand seasonal collections and increase new arrivals frequency
- **Beauty**: Highest avg order value but fewest transactions — run promotional campaigns and loyalty rewards to boost volume

### 2. Customer Targeting
- **46–55 age group** drives the most revenue — target with personalized premium offers
- Gender split is nearly equal — maintain inclusive marketing while A/B testing targeted campaigns
- Create a **VIP program** for top-spending customers with exclusive perks and early access

### 3. Time-Based Strategies
- Capitalize on **Q2 (May peak)** and **Q4 (holiday season)** with flash sales and product launches
- Address **Q3 dip (Sep–Oct)** with clearance events and back-to-school promotions
- Optimize **Saturday staffing** and inventory for the highest-traffic day

### 4. Revenue Optimization
- **Price per Unit is the #1 revenue driver** (r=0.85) — focus on premium product mix rather than quantity discounts
- Increase basket size through strategic cross-selling (e.g., Electronics + accessories)
- Implement quantity-based tiered discounts to improve the moderate quantity-revenue relationship (r=0.37)

---

## Technologies Used

| Package | Version | Purpose |
|---------|---------|---------|
| Python | 3.11 | Programming language |
| pandas | 2.0.3 | Data manipulation & analysis |
| numpy | 1.24.3 | Numerical computing |
| matplotlib | 3.7.1 | Data visualization |
| seaborn | 0.12.2 | Statistical visualization |
| scipy | 1.11.1 | Statistical functions |

---

## Learning Objectives Achieved

### Data Cleaning
- Systematic data quality assessment
- 5+ strategies for handling missing values
- Multiple approaches for duplicate detection and removal
- Text and format standardization techniques
- Statistical outlier detection (IQR, Z-Score, Modified Z-Score)
- Building modular, reusable cleaning pipelines

### Exploratory Data Analysis
- Hands-on experience in EDA workflows
- Interpreting descriptive statistics (mean, median, mode, std dev, skewness)
- Time series trend analysis (monthly, quarterly, day-of-week patterns)
- Customer demographic and purchasing behavior analysis
- Correlation analysis and interpretation
- Creating 12 types of publication-quality visualizations
- Translating data insights into actionable business recommendations

---

## How to Reproduce

```bash
# 1. Navigate to project directory
cd data_cleaning_project

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run data cleaning pipeline
cd scripts
python main_pipeline.py ../data/retail_sales_dataset.csv ../output/cleaned.csv

# 4. Run EDA analysis (generates all 12 charts + statistics)
python eda_retail_sales.py

# 5. View charts in output/eda_charts/
```

---

**Project:** OIBSIP — Oasis Infobyte Internship Program  
**Task:** Exploratory Data Analysis on Retail Sales Data  
**Created:** June 2026  
**Location:** `c:\Users\JAYANTH\OneDrive\Desktop\OIBSIP\data_cleaning_project`
