# 🧹 Data Cleaning Project - Complete Setup Guide

## Project Overview

You now have a **production-ready, modular data cleaning framework** with 5 professional scripts covering all major data cleaning concepts. This project is designed for learning and can be adapted for real-world datasets.

---

## 📂 Directory Structure

```
c:\Users\JAYANTH\OneDrive\Desktop\OIBSIP\data_cleaning_project\
│
├── 📄 README.md ..................... Complete documentation
├── 📄 QUICKSTART.md ................ 5-minute quick start
├── 📄 PROJECT_SUMMARY.md ........... This setup overview
│
├── 📁 scripts/ ..................... All Python modules
│   ├── utils.py ................... Helper functions (used by all scripts)
│   ├── 01_data_exploration.py ..... Understand raw data (START HERE)
│   ├── 02_handle_missing_values.py  5 strategies for missing data
│   ├── 03_remove_duplicates.py .... 5 methods to remove duplicates
│   ├── 04_standardization.py ...... 6 formatting techniques
│   ├── 05_outlier_detection.py .... 3 statistical methods
│   └── main_pipeline.py ........... Automated full pipeline
│
├── 📁 data/ ........................ Input datasets
│   └── sample_data.csv ............ Ready-to-use sample (1,050 rows)
│
├── 📁 output/ ..................... Cleaned dataset output
│
├── 📄 requirements.txt ............ Python dependencies (installed)
│
└── 🔧 create_sample_data.py ....... Generate new sample datasets
```

---

## 🚀 Getting Started

### Option A: 60-Second Start (Just Explore)

```bash
cd "c:\Users\JAYANTH\OneDrive\Desktop\OIBSIP\data_cleaning_project\scripts"
python 01_data_exploration.py ../data/sample_data.csv
```

### Option B: 5-Minute Learning Path

```bash
cd "c:\Users\JAYANTH\OneDrive\Desktop\OIBSIP\data_cleaning_project\scripts"

# Step 1: See what issues exist
python 01_data_exploration.py ../data/sample_data.csv

# Step 2: Fix missing values
python 02_handle_missing_values.py ../data/sample_data.csv ../output/01_missing_fixed.csv

# Step 3: Remove duplicates
python 03_remove_duplicates.py ../data/sample_data.csv ../output/02_no_duplicates.csv

# Step 4: Standardize format
python 04_standardization.py ../data/sample_data.csv ../output/03_standardized.csv

# Step 5: Handle outliers
python 05_outlier_detection.py ../data/sample_data.csv ../output/04_final_cleaned.csv
```

### Option C: Full Automation

```bash
cd "c:\Users\JAYANTH\OneDrive\Desktop\OIBSIP\data_cleaning_project\scripts"
python main_pipeline.py ../data/sample_data.csv ../output/cleaned_data.csv
```

---

## 📋 What Each Script Does

### **01_data_exploration.py** - Assess Data Quality
**Purpose**: Understand the raw data before cleaning

**What you'll learn:**
- How many rows and columns
- Data types and nullable fields
- Missing value statistics
- Duplicate records
- Statistical summary (min, max, mean, std)

**Sample output:**
```
DATA OVERVIEW
Shape: 1050 rows × 9 columns

MISSING DATA ANALYSIS
    Column         Missing_Count  Missing_Percentage
0   customer_name      213            20.29
1   email             272            25.90
2   salary             32             3.05
3   department        152            14.48
4   phone             213            20.29
```

---

### **02_handle_missing_values.py** - Fix Nulls
**Purpose**: Deal with missing/null values using appropriate strategies

**5 Strategies Demonstrated:**
1. **Remove rows with NaN** - Simple but loses data
2. **Remove columns with >50% missing** - When too sparse
3. **Impute with mean** - For numeric, averages values
4. **Impute with median** - Robust to outliers (RECOMMENDED)
5. **Impute with mode** - For categorical, uses most frequent

**When to use:**
- Mean: Normal distributions, no extreme outliers
- Median: Skewed data or with outliers
- Mode: Categorical columns
- Deletion: Random missing, <5% of data

---

### **03_remove_duplicates.py** - Eliminate Duplicates
**Purpose**: Remove duplicate records

**5 Methods Shown:**
1. **Complete duplicates** - All columns identical
2. **Subset duplicates** - Specific columns only (e.g., ID columns)
3. **Identify only** - Find duplicates without removing
4. **Single column** - Keep unique values in one column
5. **With NaN** - Handle NULL values in duplicate check

**When to use:**
- Complete remove: Exact duplicates from data entry
- Subset remove: Duplicate IDs but different details
- Identify first: Manual review before deletion
- Column-specific: Primary key deduplication

---

### **04_standardization.py** - Format Consistency
**Purpose**: Ensure consistent formatting across all data

**6 Standardization Methods:**
1. **Text casing** - Convert to lowercase/uppercase/title
   - Example: "JOHN" + "john" + "John" → "john"
   
2. **Trim whitespace** - Remove leading/trailing spaces
   - Example: " text " → "text"
   
3. **Column names** - Consistent naming convention
   - Example: "Customer Name" → "customer_name"
   
4. **Date format** - Standard datetime format
   - Example: "01/15/2023" + "2023-01-15" → "2023-01-15"
   
5. **Numeric precision** - Consistent decimal places
   - Example: 10.123 + 10.1 → 10.12 (2 decimals)
   
6. **Special values** - Normalize missing value indicators
   - Example: "N/A" + "null" + "-" → NaN

---

### **05_outlier_detection.py** - Find Extreme Values
**Purpose**: Identify and handle outliers that skew analysis

**3 Statistical Methods:**

1. **IQR Method** (Most Common)
   - Formula: Lower = Q1 - 1.5×IQR, Upper = Q3 + 1.5×IQR
   - Good for: General purpose
   - Detects: ~0.7% of normal data as outliers

2. **Z-Score Method**
   - Formula: Z = (X - Mean) / Std Dev
   - Good for: Normal distributions
   - Standard threshold: 3 (0.3% of data)

3. **Modified Z-Score** (Most Robust)
   - Uses median instead of mean
   - Good for: Non-normal, small datasets
   - Best for: Real-world data

**3 Handling Strategies:**
- **Remove**: Delete outlier rows (loses data)
- **Cap**: Clip to bounds (preserves record)
- **Flag**: Mark with indicator column (manual review)

---

## 📊 Sample Data Specifications

**File**: `data/sample_data.csv`

**Size**: 1,050 rows × 9 columns

**Data Quality Issues** (30% of cells need cleaning):

| Column | Type | Missing | Duplicates | Outliers | Format Issues |
|--------|------|---------|-----------|----------|--------------|
| customer_id | int | 0% | ✓ | - | - |
| customer_name | str | 20% | - | - | Inconsistent case |
| email | str | 26% | - | - | Various formats |
| age | int | 0% | - | - | - |
| salary | float | 3% | - | ✓ | - |
| department | str | 14% | - | - | Case variations |
| join_date | date | 0% | - | - | Already standard |
| performance_score | float | 0% | - | - | - |
| phone | str | 20% | - | - | 4 different formats |

**Total messy data**: 30% of cells across all columns

---

## 🎯 Typical Workflow Example

### Scenario: You have a messy customer database

```bash
# Step 1: Understand the problems
python 01_data_exploration.py ../data/customers.csv
# → Discover: 25% missing emails, 500 duplicate records, salary outliers

# Step 2: Decide approach based on findings
# → Decision: Fix missing emails, remove duplicates, cap outliers

# Step 3: Apply individual steps with your chosen strategies
python 02_handle_missing_values.py ../data/customers.csv ../data/step1.csv
python 03_remove_duplicates.py ../data/step1.csv ../data/step2.csv
python 05_outlier_detection.py ../data/step2.csv ../data/cleaned_customers.csv

# Step 4: Validate results
python 01_data_exploration.py ../data/cleaned_customers.csv
# → Confirm: 0% missing, 0% duplicates, outliers handled
```

---

## 💻 Running Scripts: Different Approaches

### Method 1: From VS Code
```
1. Open terminal in VS Code
2. Navigate: cd scripts
3. Run: python 01_data_exploration.py ../data/sample_data.csv
```

### Method 2: From PowerShell/Command Prompt
```powershell
cd "c:\Users\JAYANTH\OneDrive\Desktop\OIBSIP\data_cleaning_project\scripts"
python 01_data_exploration.py ../data/sample_data.csv
```

### Method 3: Run Python Script Directly
```powershell
# From project root
python scripts\01_data_exploration.py data\sample_data.csv
```

---

## 🔧 Using Your Own Data

### To clean your own CSV file:

1. **Place file** in `data/` folder
   ```bash
   copy your_file.csv data\
   ```

2. **Explore** to assess issues
   ```bash
   cd scripts
   python 01_data_exploration.py ../data/your_file.csv
   ```

3. **Choose relevant steps** based on your issues

4. **Run those steps** with your file
   ```bash
   python 02_handle_missing_values.py ../data/your_file.csv ../output/cleaned.csv
   ```

### Supported formats:
- CSV (primary)
- Can adapt scripts for Excel, JSON, etc.

---

## 📚 Educational Value

### This project teaches:

✅ **Data Assessment**: Understand data quality issues  
✅ **Strategic thinking**: Choose appropriate methods  
✅ **Multiple approaches**: See different solutions  
✅ **Implementation**: Write production-quality code  
✅ **Best practices**: Professional workflows  
✅ **Modularity**: Reusable, maintainable code  
✅ **Documentation**: Clear, well-commented code  
✅ **Scalability**: Apply to any dataset  

### Interview talking points:
- "I cleaned a dataset with 30% quality issues"
- "Used median imputation for robust missing value handling"
- "Applied multiple outlier detection methods (IQR, Z-score, Modified Z-score)"
- "Built modular, reusable data cleaning pipeline"
- "Demonstrated professional data quality assessment workflow"

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'pandas'"
**Solution**: Install dependencies
```bash
cd "c:\Users\JAYANTH\OneDrive\Desktop\OIBSIP\data_cleaning_project"
pip install -r requirements.txt
```

### Issue: "FileNotFoundError"
**Solution**: Check you're running from `scripts/` directory with correct relative paths
```bash
cd data_cleaning_project/scripts
# Then run with ../data/file.csv paths
```

### Issue: Large dataset running slowly
**Solution**: Process in chunks
```python
# Modify scripts to use:
for chunk in pd.read_csv('file.csv', chunksize=10000):
    # Process chunk
    pass
```

### Issue: Output files not created
**Solution**: Ensure `output/` directory exists and specify full path
```bash
python 02_handle_missing_values.py ../data/file.csv ../output/cleaned.csv
```

---

## 📖 Additional Resources

### Kaggle Datasets to Practice:
- NYC Airbnb: https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data
- YouTube Trending: https://www.kaggle.com/datasets/datasnaek/youtube-new

### Learn More:
- Pandas docs: https://pandas.pydata.org/docs/
- Data cleaning guide: https://www.kaggle.com/learn/data-cleaning
- Outlier detection: https://scikit-learn.org/stable/modules/outlier_detection.html

---

## ✅ Verification Checklist

Your project is set up if:
- ✓ All 7 script files exist in `scripts/` directory
- ✓ `sample_data.csv` exists in `data/` directory
- ✓ `output/` directory exists and is empty
- ✓ Dependencies installed (pandas, numpy, scipy, etc.)
- ✓ Can run: `python 01_data_exploration.py ../data/sample_data.csv`
- ✓ See data summary without errors

---

## 🎓 Recommended Learning Sequence

1. **Week 1: Fundamentals**
   - Run 01_data_exploration.py multiple times
   - Understand each metric
   - Review sample data quality issues

2. **Week 2: Missing Values**
   - Study 02_handle_missing_values.py deeply
   - Try all 5 strategies
   - Understand when each applies

3. **Week 3: Duplicates & Standardization**
   - Experiment with 03_remove_duplicates.py
   - Practice 04_standardization.py
   - See formatting consistency

4. **Week 4: Outliers & Integration**
   - Master 05_outlier_detection.py
   - Build custom pipeline
   - Apply to own data

5. **Week 5: Real Data**
   - Download Kaggle dataset
   - Apply full workflow
   - Document your process

---

## 🎉 Ready to Begin!

Your data cleaning project is complete and ready to use. All files are in place, dependencies are installed, and sample data is ready.

### Start with:
```bash
cd "c:\Users\JAYANTH\OneDrive\Desktop\OIBSIP\data_cleaning_project\scripts"
python 01_data_exploration.py ../data/sample_data.csv
```

**Next**: Read the output carefully to understand the data quality issues, then decide which cleaning steps are needed.

---

**Good luck with your data cleaning journey!** 🧹📊

Created: June 14, 2026
Location: `c:\Users\JAYANTH\OneDrive\Desktop\OIBSIP\data_cleaning_project`
