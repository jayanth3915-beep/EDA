# Quick Start Guide

## Get Started in 5 Minutes!

### Step 1: Install Dependencies
```bash
cd data_cleaning_project
pip install -r requirements.txt
```

### Step 2: Create Sample Data (Optional)
If you don't have your own CSV yet, create sample data to practice with:

```bash
python create_sample_data.py
# This creates: sample_data.csv with common data quality issues
```

### Step 3: Run Data Exploration
```bash
cd scripts
python 01_data_exploration.py ../data/sample_data.csv
```

You'll see:
- Data shape and types
- Missing values report
- Duplicate records
- Statistical summary

### Step 4: Run Each Cleaning Step

**Handle Missing Values:**
```bash
python 02_handle_missing_values.py ../data/sample_data.csv ../output/step2.csv
```

**Remove Duplicates:**
```bash
python 03_remove_duplicates.py ../data/sample_data.csv ../output/step3.csv
```

**Standardize Data:**
```bash
python 04_standardization.py ../data/sample_data.csv ../output/step4.csv
```

**Detect Outliers:**
```bash
python 05_outlier_detection.py ../data/sample_data.csv ../output/step5.csv
```

### Step 5: Review Output
Check the `output/` directory for cleaned data files!

---

## Using Your Own Data

1. Place your CSV in the `data/` folder
2. Run: `python 01_data_exploration.py ../data/your_file.csv`
3. Choose appropriate cleaning steps based on issues found
4. Run individual steps or full pipeline

---

## What You'll Learn

- **Data exploration**: Understanding data quality issues
- **Missing value handling**: Multiple imputation strategies
- **Duplicate removal**: Finding and eliminating repeats
- **Standardization**: Consistent formatting across data
- **Outlier detection**: Identifying extreme values statistically

Each step includes multiple strategies with clear explanations!

---

## Next Steps

- Modify scripts for your specific needs
- Combine steps into custom pipelines
- Apply to real-world datasets (Kaggle links in README.md)
- Share your cleaned datasets!

**Questions?** Check the docstrings in each script:
```python
# In Python or IPython
import scripts.utils as u
help(u.load_data)
```
