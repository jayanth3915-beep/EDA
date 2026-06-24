# Data Cleaning Project

A comprehensive, modular Python project for learning and implementing data cleaning techniques. This project demonstrates industry-best practices for handling real-world messy data.

## Project Structure

```
data_cleaning_project/
├── data/                          # Raw input data
│   └── your_data.csv             # Place your CSV file here
├── scripts/                       # Python modules for each cleaning step
│   ├── utils.py                  # Utility functions & helpers
│   ├── 01_data_exploration.py    # Step 1: Understand the raw data
│   ├── 02_handle_missing_values.py  # Step 2: Deal with null/NaN values
│   ├── 03_remove_duplicates.py   # Step 3: Remove duplicate records
│   ├── 04_standardization.py     # Step 4: Ensure consistency in format
│   ├── 05_outlier_detection.py   # Step 5: Identify & handle outliers
│   └── main_pipeline.py          # Run complete pipeline
├── output/                        # Cleaned/processed output data
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## Key Concepts & Challenges Covered

### 1. **Data Integrity** 
   - Ensuring accuracy and consistency throughout cleaning
   - Validating data transformations
   - Tracking data changes

### 2. **Missing Data Handling**
   - Identifying missing values (NULL, NaN, empty strings)
   - Strategies:
     - **Deletion**: Remove rows/columns with too many missing values
     - **Imputation**: Fill with mean, median, mode, or forward fill
     - **Interpolation**: Use statistical methods to estimate values
   - Domain knowledge application

### 3. **Duplicate Removal**
   - Detecting complete duplicates (all columns identical)
   - Partial duplicates (specific columns only)
   - Strategies:
     - Keep first/last occurrence
     - Remove all duplicates
     - Flag duplicates for manual review

### 4. **Standardization & Formatting**
   - **Text normalization**: Case conversion, whitespace trimming
   - **Column naming**: Consistent, descriptive names
   - **Date formatting**: Standard datetime formats
   - **Numeric formatting**: Consistent decimal places
   - **Unit conversion**: Convert to standard units
   - **Special value replacement**: Handle 'N/A', 'null', '-', etc.

### 5. **Outlier Detection & Handling**
   - **IQR Method**: Interquartile range approach
   - **Z-Score**: Standard deviation-based detection
   - **Modified Z-Score**: Robust for non-normal distributions
   - Strategies:
     - Removal: Delete outlier records
     - Capping: Clip values to bounds
     - Flagging: Mark for manual review
     - Transformation: Apply statistical transformations

## Installation & Setup

### 1. Install Python Dependencies

```bash
# Navigate to project directory
cd data_cleaning_project

# Install required packages
pip install -r requirements.txt
```

### 2. Prepare Your Data

Place your CSV file in the `data/` directory:
```bash
cp your_data.csv data/your_data.csv
```

## Usage

### Option 1: Run Complete Pipeline

```bash
# Quick start - runs all 5 steps
cd scripts
python main_pipeline.py ../data/your_data.csv ../output/cleaned_data.csv
```

### Option 2: Run Individual Steps

Each step can be run independently:

**Step 1: Data Exploration**
```bash
python 01_data_exploration.py ../data/your_data.csv
```
- Displays data shape, types, and statistics
- Identifies missing values and duplicates
- Shows potential data quality issues

**Step 2: Handle Missing Values**
```bash
python 02_handle_missing_values.py ../data/your_data.csv ../output/step2_missing_handled.csv
```
- Multiple strategies demonstrated:
  - Remove rows/columns with missing values
  - Impute with mean, median, mode
  - Forward fill (for time-series)

**Step 3: Remove Duplicates**
```bash
python 03_remove_duplicates.py ../data/your_data.csv ../output/step3_no_duplicates.csv
```
- Detect complete duplicates
- Identify duplicates by specific columns
- Review before removal

**Step 4: Standardization**
```bash
python 04_standardization.py ../data/your_data.csv ../output/step4_standardized.csv
```
- Normalize text formatting
- Standardize column names
- Convert dates to consistent format
- Handle special values

**Step 5: Outlier Detection**
```bash
python 05_outlier_detection.py ../data/your_data.csv ../output/step5_outliers_handled.csv
```
- Multiple detection methods
- Multiple handling strategies
- Preserve or flag outliers

### Option 3: Custom Workflows

Modify `scripts/main_pipeline.py` to create custom cleaning workflows specific to your needs.

## Working with Your Data

### Example: NYC Airbnb Dataset

```bash
# 1. Download NYC Airbnb data from Kaggle
# https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data

# 2. Place in data directory
cp AB_NYC_2019.csv data/

# 3. Run full pipeline
cd scripts
python main_pipeline.py ../data/AB_NYC_2019.csv ../output/AB_NYC_2019_cleaned.csv
```

### Example: YouTube Trending Dataset

```bash
# 1. Download YouTube data from Kaggle
# https://www.kaggle.com/datasets/datasnaek/youtube-new

# 2. Place in data directory
cp USvideos.csv data/

# 3. Run exploration first
python 01_data_exploration.py ../data/USvideos.csv

# 4. Then run full pipeline
python main_pipeline.py ../data/USvideos.csv ../output/USvideos_cleaned.csv
```

## Common Issues & Solutions

### Issue: ModuleNotFoundError

**Solution**: Make sure you're running scripts from the `scripts/` directory and have installed dependencies:
```bash
pip install -r requirements.txt
```

### Issue: File Not Found

**Solution**: Use correct relative paths relative to where you're running the script:
```bash
# Run from scripts directory
cd scripts
python 01_data_exploration.py ../data/your_data.csv
```

### Issue: Memory Error with Large Datasets

**Solution**: Process in chunks or filter before loading:
```python
# Load only specific columns
df = pd.read_csv('large_file.csv', usecols=['col1', 'col2', 'col3'])

# Or use chunks
for chunk in pd.read_csv('large_file.csv', chunksize=10000):
    # Process chunk
    pass
```

## Best Practices

1. **Always backup original data** - Never modify raw data in place
2. **Document your changes** - Log what cleaning steps were applied and why
3. **Validate results** - Check cleaned data against domain knowledge
4. **Iterative process** - Cleaning often requires multiple passes
5. **Statistical approach** - Use multiple detection methods and compare
6. **Domain knowledge** - Apply business logic, not just statistical rules
7. **Version control** - Track your cleaning scripts and procedures

## Learning Path

1. **Start**: Run `01_data_exploration.py` to understand your data
2. **Identify**: Check what issues exist (missing values, duplicates, etc.)
3. **Choose**: Select relevant cleaning strategies
4. **Execute**: Run individual step scripts
5. **Validate**: Check intermediate outputs before proceeding
6. **Iterate**: Repeat as needed for your specific dataset
7. **Integrate**: Combine into `main_pipeline.py` for automation

## Extending the Project

Add your own cleaning steps:

```python
# In scripts/06_my_custom_step.py
import pandas as pd
from utils import load_data, save_data

def my_cleaning_function(df):
    """Your custom cleaning logic"""
    df_cleaned = df.copy()
    # Your code here
    return df_cleaned

def main(file_path, output_file=None):
    df = load_data(file_path)
    df_cleaned = my_cleaning_function(df)
    if output_file:
        save_data(df_cleaned, output_file)
    return df_cleaned

if __name__ == "__main__":
    main("../data/your_data.csv")
```

## Resources

- **Pandas Documentation**: https://pandas.pydata.org/docs/
- **NumPy Documentation**: https://numpy.org/doc/
- **Data Cleaning Best Practices**: https://www.kaggle.com/learn/data-cleaning
- **Outlier Detection**: https://scikit-learn.org/stable/modules/outlier_detection.html
- **Kaggle Datasets**: https://www.kaggle.com/datasets

## Project Goals

By completing this project, you'll learn:

✓ How to systematically assess data quality  
✓ Multiple strategies for handling missing values  
✓ Techniques for identifying and removing duplicates  
✓ Standardization methods for consistent data  
✓ Statistical approaches to outlier detection  
✓ Best practices for reproducible data cleaning  
✓ How to create modular, reusable code  
✓ Professional data cleaning workflows  

## Questions & Troubleshooting

For detailed function documentation, check docstrings in each script:
```python
python -c "import scripts.utils as u; help(u.load_data)"
```

## License

This project is open source and available for educational use.

---

**Happy Data Cleaning!** 🧹

Remember: "Garbage in, garbage out" - Quality data cleaning leads to quality insights!
