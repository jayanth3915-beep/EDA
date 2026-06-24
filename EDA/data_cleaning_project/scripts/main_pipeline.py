"""
DATA CLEANING PIPELINE
Main script that orchestrates the complete data cleaning workflow

Usage:
    python main_pipeline.py <input_file.csv> [output_file.csv]

Example:
    python main_pipeline.py ../data/raw_data.csv ../output/cleaned_data.csv
"""

import sys
import pandas as pd
from pathlib import Path
import importlib.util

# Import all cleaning modules
from utils import load_data, save_data, get_data_info

# Dynamic imports for scripts with numeric prefixes
def import_module_by_name(script_name):
    """Dynamically import modules with numeric prefixes"""
    spec = importlib.util.spec_from_file_location(script_name, f"{script_name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

# Import all steps
step01 = import_module_by_name("01_data_exploration")
step02 = import_module_by_name("02_handle_missing_values")
step03 = import_module_by_name("03_remove_duplicates")
step04 = import_module_by_name("04_standardization")
step05 = import_module_by_name("05_outlier_detection")

explore_data = step01.explore_data
handle_missing_values = step02.handle_missing_values
remove_duplicates = step03.remove_duplicates
standardize_data = step04.standardize_data
detect_outliers = step05.detect_outliers


def run_complete_pipeline(input_file, output_file=None):
    """
    Run complete data cleaning pipeline on input file
    
    Steps:
    1. Data Exploration: Understand the raw data
    2. Handle Missing Values: Impute or remove nulls
    3. Remove Duplicates: Eliminate duplicate records
    4. Standardization: Format consistency
    5. Outlier Detection: Identify and handle outliers
    
    Args:
        input_file (str): Path to raw CSV file
        output_file (str): Path to save final cleaned data
    """
    
    print("\n" + "="*70)
    print(" "*15 + "DATA CLEANING PIPELINE")
    print("="*70)
    
    # Verify input file exists
    if not Path(input_file).exists():
        print(f"✗ File not found: {input_file}")
        return None
    
    # Set default output file if not provided
    if output_file is None:
        input_path = Path(input_file)
        output_dir = input_path.parent.parent / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
        output_file = output_dir / f"{input_path.stem}_cleaned.csv"

    output_file = str(output_file)
    
    print(f"\nInput file: {input_file}")
    print(f"Output file: {output_file}")
    
    # STEP 1: DATA EXPLORATION
    print("\n" + "="*70)
    print("STEP 1: DATA EXPLORATION")
    print("="*70)
    df = explore_data(input_file)
    if df is None:
        return None
    
    initial_rows = len(df)
    initial_cols = len(df.columns)
    
    # STEP 2: HANDLE MISSING VALUES (operate on the DataFrame so changes persist)
    print("\n" + "="*70)
    print("STEP 2: HANDLING MISSING VALUES")
    print("="*70)
    df = handle_missing_values(df, strategy='all', output_file=None)

    # STEP 3: REMOVE DUPLICATES (operate on the in-memory DataFrame)
    print("\n" + "="*70)
    print("STEP 3: REMOVING DUPLICATES")
    print("="*70)
    df = step03.remove_complete_duplicates(df)
    duplicates_removed = initial_rows - len(df)

    # STEP 4: STANDARDIZATION & FORMATTING (use functions that accept DataFrame)
    print("\n" + "="*70)
    print("STEP 4: STANDARDIZATION & FORMATTING")
    print("="*70)
    df = step04.trim_whitespace(df)
    df = step04.standardize_column_names(df)
    df = step04.standardize_text_case(df, case='lower')
    df = step04.replace_special_values(df)
    df = step04.standardize_numeric_format(df)

    # STEP 5: OUTLIER DETECTION & HANDLING (operate on in-memory DataFrame)
    print("\n" + "="*70)
    print("STEP 5: OUTLIER DETECTION & HANDLING")
    print("="*70)
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    if numeric_cols:
        df = step05.cap_outliers_iqr(df, numeric_cols[0])
    
    # FINAL SUMMARY
    print("\n" + "="*70)
    print("CLEANING PIPELINE COMPLETE - SUMMARY")
    print("="*70)
    
    final_rows = len(df)
    final_cols = len(df.columns)
    
    print(f"\nData Shape:")
    print(f"  Initial:  {initial_rows:,} rows × {initial_cols:,} columns")
    print(f"  Final:    {final_rows:,} rows × {final_cols:,} columns")
    print(f"  Change:   -{initial_rows-final_rows:,} rows ({(initial_rows-final_rows)/initial_rows*100:.1f}%)")
    
    print(f"\nData Quality:")
    print(f"  Missing values: {df.isnull().sum().sum()}")
    print(f"  Duplicates: {df.duplicated().sum()}")
    print(f"  Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Save final cleaned data
    save_data(df, output_file)
    
    print("\n" + "="*70)
    print("✓ Data cleaning pipeline completed successfully!")
    print("="*70 + "\n")
    
    return df


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main_pipeline.py <input_file.csv> [output_file.csv]")
        print("\nExample:")
        print("  python main_pipeline.py ../data/raw_data.csv ../output/cleaned_data.csv")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    df = run_complete_pipeline(input_file, output_file)
