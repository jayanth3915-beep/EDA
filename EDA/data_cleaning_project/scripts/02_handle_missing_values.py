"""
Step 2: HANDLING MISSING VALUES
Purpose: Deal with missing/null values in your dataset

Strategies:
1. Deletion: Remove rows/columns with missing values
2. Imputation: Fill with mean, median, mode, or forward fill
3. Interpolation: Use statistical methods to estimate values
4. Domain Knowledge: Use business logic to fill values
"""

import pandas as pd
import numpy as np
from utils import load_data, save_data, get_missing_data_report
import sys


def remove_rows_with_missing(df, threshold=0):
    """
    Remove rows that have missing values
    
    Args:
        df (pd.DataFrame): Input data
        threshold (float): Max percentage of missing values per row (0-100)
        
    Returns:
        pd.DataFrame: Cleaned data
    """
    print("\n" + "-"*60)
    print("STRATEGY 1: Remove Rows with Missing Values")
    print("-"*60)
    
    initial_rows = len(df)
    
    if threshold > 0:
        # Remove rows where missing percentage exceeds threshold
        missing_pct = df.isnull().sum(axis=1) / len(df.columns) * 100
        df_cleaned = df[missing_pct <= threshold].copy()
    else:
        # Remove rows with ANY missing values
        df_cleaned = df.dropna()
    
    rows_removed = initial_rows - len(df_cleaned)
    print(f"Rows removed: {rows_removed} ({rows_removed/initial_rows*100:.2f}%)")
    print(f"Rows remaining: {len(df_cleaned)}")
    
    return df_cleaned


def remove_columns_with_missing(df, threshold=50):
    """
    Remove columns that have too many missing values
    
    Args:
        df (pd.DataFrame): Input data
        threshold (float): Max percentage of missing values (0-100)
        
    Returns:
        pd.DataFrame: Cleaned data
    """
    print("\n" + "-"*60)
    print(f"STRATEGY 2: Remove Columns with >{threshold}% Missing Values")
    print("-"*60)
    
    initial_cols = len(df.columns)
    
    # Calculate missing percentage per column
    missing_pct = df.isnull().sum() / len(df) * 100
    cols_to_drop = missing_pct[missing_pct > threshold].index.tolist()
    
    df_cleaned = df.drop(columns=cols_to_drop)
    
    print(f"Columns removed: {len(cols_to_drop)} ({len(cols_to_drop)/initial_cols*100:.2f}%)")
    if cols_to_drop:
        print(f"Removed: {', '.join(cols_to_drop)}")
    print(f"Columns remaining: {len(df_cleaned)}")
    
    return df_cleaned


def impute_numeric_mean(df, columns=None):
    """
    Fill numeric missing values with mean
    
    Args:
        df (pd.DataFrame): Input data
        columns (list): Specific columns to impute, or None for all numeric
        
    Returns:
        pd.DataFrame: Cleaned data
    """
    print("\n" + "-"*60)
    print("STRATEGY 3: Impute Numeric Missing Values with Mean")
    print("-"*60)
    
    df_cleaned = df.copy()
    
    if columns is None:
        # Find all numeric columns with missing values
        columns = df_cleaned.select_dtypes(include=[np.number]).columns[
            df_cleaned.select_dtypes(include=[np.number]).isnull().any()
        ].tolist()
    
    for col in columns:
        if df_cleaned[col].isnull().sum() > 0:
            mean_value = df_cleaned[col].mean()
            df_cleaned[col].fillna(mean_value, inplace=True)
            print(f"✓ {col}: Filled {df[col].isnull().sum()} values with mean={mean_value:.2f}")
    
    return df_cleaned


def impute_numeric_median(df, columns=None):
    """
    Fill numeric missing values with median (more robust to outliers)
    
    Args:
        df (pd.DataFrame): Input data
        columns (list): Specific columns to impute, or None for all numeric
        
    Returns:
        pd.DataFrame: Cleaned data
    """
    print("\n" + "-"*60)
    print("STRATEGY 4: Impute Numeric Missing Values with Median")
    print("-"*60)
    
    df_cleaned = df.copy()
    
    if columns is None:
        columns = df_cleaned.select_dtypes(include=[np.number]).columns[
            df_cleaned.select_dtypes(include=[np.number]).isnull().any()
        ].tolist()
    
    for col in columns:
        if df_cleaned[col].isnull().sum() > 0:
            median_value = df_cleaned[col].median()
            df_cleaned[col].fillna(median_value, inplace=True)
            print(f"✓ {col}: Filled {df[col].isnull().sum()} values with median={median_value:.2f}")
    
    return df_cleaned


def impute_categorical_mode(df, columns=None):
    """
    Fill categorical missing values with mode (most frequent value)
    
    Args:
        df (pd.DataFrame): Input data
        columns (list): Specific columns to impute, or None for all object types
        
    Returns:
        pd.DataFrame: Cleaned data
    """
    print("\n" + "-"*60)
    print("STRATEGY 5: Impute Categorical Missing Values with Mode")
    print("-"*60)
    
    df_cleaned = df.copy()
    # Ensure whitespace-only strings are treated as missing
    df_cleaned = df_cleaned.replace(r'^\s*$', np.nan, regex=True)
    
    if columns is None:
        # Find all object columns with missing values
        columns = df_cleaned.select_dtypes(include=['object']).columns[
            df_cleaned.select_dtypes(include=['object']).isnull().any()
        ].tolist()
    
    for col in columns:
        if df_cleaned[col].isnull().sum() > 0:
            # Impute categorical missing values with a clear placeholder
            fill_value = 'Unknown'
            df_cleaned[col].fillna(fill_value, inplace=True)
            print(f"✓ {col}: Filled {df[col].isnull().sum()} values with '{fill_value}'")
    
    return df_cleaned


def impute_forward_fill(df):
    """
    Fill missing values using forward fill (propagate last valid value)
    Useful for time-series data
    
    Args:
        df (pd.DataFrame): Input data
        
    Returns:
        pd.DataFrame: Cleaned data
    """
    print("\n" + "-"*60)
    print("STRATEGY 6: Forward Fill (Time-Series)")
    print("-"*60)
    
    df_cleaned = df.fillna(method='ffill')
    print(f"✓ Forward fill applied (propagate last valid value)")
    
    return df_cleaned


def handle_missing_values(file_path_or_df, strategy='all', output_file=None):
    """
    Main function to demonstrate different missing value handling strategies
    
    Args:
        file_path (str): Path to CSV file
        strategy (str): Which strategy to use ('all', 'remove_rows', 'impute_mean', etc.)
        output_file (str): Path to save cleaned data
    """
    
    print("\n" + "="*60)
    print("STEP 2: HANDLING MISSING VALUES")
    print("="*60)
    
    # Accept either a file path or a DataFrame
    if isinstance(file_path_or_df, pd.DataFrame):
        df = file_path_or_df.copy()
    else:
        df = load_data(file_path_or_df)
        if df is None:
            return None

    # Treat empty/whitespace-only strings as missing across the dataframe
    df = df.replace(r'^\s*$', np.nan, regex=True)
    
    print("\nInitial missing data report:")
    print(get_missing_data_report(df).to_string() if len(get_missing_data_report(df)) > 0 else "No missing values")
    
    # Apply selected strategy
    if strategy == 'all':
        print("\n\nDemonstrating multiple strategies...\n")
        # Strategy 1: Remove rows
        df_strategy1 = remove_rows_with_missing(df.copy())
        
        # Strategy 2: Remove high-missing columns
        df_strategy2 = remove_columns_with_missing(df.copy(), threshold=50)
        
        # Strategy 3: Impute numeric with mean
        df_strategy3 = impute_numeric_mean(df.copy())
        
        # Strategy 4: Impute numeric with median
        df_strategy4 = impute_numeric_median(df.copy())
        
        # Strategy 5: Impute categorical with mode
        df_strategy5 = impute_categorical_mode(df.copy())
        
        # Return the median imputation as default cleaned version
        df_cleaned = df_strategy5
    
    # Final check
    print("\n" + "="*60)
    print("FINAL MISSING DATA REPORT")
    print("="*60)
    final_missing = get_missing_data_report(df_cleaned)
    if len(final_missing) > 0:
        print(final_missing.to_string(index=False))
    else:
        print("✓ All missing values handled!")
    
    # Save if requested
    if output_file:
        save_data(df_cleaned, output_file)
    
    return df_cleaned


if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        file_path = "../data/sample_data.csv"
        output_file = "../output/cleaned_missing_values.csv"
    
    df = handle_missing_values(file_path, strategy='all', output_file=output_file)
    print("\n✓ Missing value handling complete!")
