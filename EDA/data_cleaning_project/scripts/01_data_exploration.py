"""
Step 1: DATA EXPLORATION
Purpose: Understand the structure and quality of your raw data
This is the FIRST step in any data cleaning process
"""

import pandas as pd
from utils import load_data, get_data_info, get_missing_data_report, get_duplicate_report
import sys


def explore_data(file_path):
    """
    Explore and analyze raw data
    
    Args:
        file_path (str): Path to CSV file
    """
    
    print("\n" + "="*60)
    print("STEP 1: DATA EXPLORATION")
    print("="*60)
    
    # Load data
    df = load_data(file_path)
    if df is None:
        return None
    
    # Get basic information
    get_data_info(df)
    
    # Missing data analysis
    print("\n" + "="*60)
    print("MISSING DATA ANALYSIS")
    print("="*60)
    missing_report = get_missing_data_report(df)
    if len(missing_report) > 0:
        print(missing_report.to_string(index=False))
    else:
        print("✓ No missing values found!")
    
    # Duplicate analysis
    print("\n" + "="*60)
    print("DUPLICATE RECORDS ANALYSIS")
    print("="*60)
    dup_report = get_duplicate_report(df)
    print(f"Total duplicate rows: {dup_report['total_duplicate_rows']} ({dup_report['duplicate_rows_percentage']}%)")
    if dup_report['columns_with_duplicates']:
        print("\nColumns with duplicate values:")
        for col, count in dup_report['columns_with_duplicates'].items():
            print(f"  - {col}: {count} duplicates")
    else:
        print("✓ No duplicate values found!")
    
    # Statistical summary
    print("\n" + "="*60)
    print("STATISTICAL SUMMARY (Numeric Columns)")
    print("="*60)
    print(df.describe().to_string())
    
    # Data type issues
    print("\n" + "="*60)
    print("POTENTIAL DATA TYPE ISSUES")
    print("="*60)
    for col in df.columns:
        if df[col].dtype == 'object':
            unique_count = df[col].nunique()
            print(f"'{col}': {unique_count} unique values (dtype: object)")
    
    return df


if __name__ == "__main__":
    # To use this script, provide your CSV file path as argument
    # Example: python 01_data_exploration.py ../data/your_data.csv
    
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        # Default path for testing
        file_path = "../data/sample_data.csv"
    
    df = explore_data(file_path)
    print("\n✓ Exploration complete! Use this information to guide your cleaning steps.")
