"""
Step 3: REMOVING DUPLICATES
Purpose: Identify and remove duplicate records from your dataset

Types of duplicates:
1. Complete duplicates: All columns identical
2. Partial duplicates: Some columns identical
3. Near-duplicates: Similar but not exact matches
"""

import pandas as pd
from utils import load_data, save_data, get_duplicate_report
import sys


def remove_complete_duplicates(df, keep='first'):
    """
    Remove rows that are completely identical across all columns
    
    Args:
        df (pd.DataFrame): Input data
        keep (str): Which duplicate to keep - 'first', 'last', or False (remove all)
        
    Returns:
        pd.DataFrame: Deduplicated data
    """
    print("\n" + "-"*60)
    print("STRATEGY 1: Remove Complete Duplicates (All Columns)")
    print("-"*60)
    
    initial_rows = len(df)
    df_cleaned = df.drop_duplicates(keep=keep)
    rows_removed = initial_rows - len(df_cleaned)
    
    print(f"Rows removed: {rows_removed}")
    print(f"Rows remaining: {len(df_cleaned)}")
    if rows_removed > 0:
        print(f"✓ Duplicate removal complete ({rows_removed/initial_rows*100:.2f}% removed)")
    else:
        print("✓ No complete duplicates found!")
    
    return df_cleaned


def remove_duplicates_subset(df, subset_columns, keep='first'):
    """
    Remove duplicates based on specific columns only
    Useful when some columns may vary but others should be unique
    
    Args:
        df (pd.DataFrame): Input data
        subset_columns (list): Columns to consider for duplicate detection
        keep (str): Which duplicate to keep - 'first', 'last', or False
        
    Returns:
        pd.DataFrame: Deduplicated data
    """
    print("\n" + "-"*60)
    print(f"STRATEGY 2: Remove Duplicates Based on Subset of Columns")
    print(f"Columns considered: {', '.join(subset_columns)}")
    print("-"*60)
    
    initial_rows = len(df)
    df_cleaned = df.drop_duplicates(subset=subset_columns, keep=keep)
    rows_removed = initial_rows - len(df_cleaned)
    
    print(f"Rows removed: {rows_removed}")
    print(f"Rows remaining: {len(df_cleaned)}")
    if rows_removed > 0:
        print(f"✓ Duplicate removal complete ({rows_removed/initial_rows*100:.2f}% removed)")
    else:
        print("✓ No duplicates found in these columns!")
    
    return df_cleaned


def identify_duplicate_rows(df, subset_columns=None):
    """
    Identify and display duplicate rows without removing them
    Useful for manual review
    
    Args:
        df (pd.DataFrame): Input data
        subset_columns (list): Columns to consider, or None for all columns
        
    Returns:
        pd.DataFrame: All duplicate rows
    """
    print("\n" + "-"*60)
    print("STRATEGY 3: Identify Duplicate Rows (No Removal)")
    print("-"*60)
    
    if subset_columns is None:
        duplicates = df[df.duplicated(keep=False)].sort_values(by=list(df.columns))
    else:
        duplicates = df[df.duplicated(subset=subset_columns, keep=False)].sort_values(by=subset_columns)
    
    if len(duplicates) > 0:
        print(f"Found {len(duplicates)} rows that are duplicates (including originals)")
        print("\nFirst 10 duplicate rows:")
        print(duplicates.head(10).to_string())
        return duplicates
    else:
        print("✓ No duplicates found!")
        return pd.DataFrame()


def remove_duplicates_by_column(df, column, keep='first'):
    """
    Remove duplicates in a specific column
    Keeps unique values, removes subsequent occurrences
    
    Args:
        df (pd.DataFrame): Input data
        column (str): Column to deduplicate
        keep (str): 'first' or 'last'
        
    Returns:
        pd.DataFrame: Deduplicated data
    """
    print("\n" + "-"*60)
    print(f"STRATEGY 4: Remove Duplicates in '{column}' Column")
    print("-"*60)
    
    initial_rows = len(df)
    df_cleaned = df.drop_duplicates(subset=[column], keep=keep)
    rows_removed = initial_rows - len(df_cleaned)
    
    print(f"Unique values kept: {df_cleaned[column].nunique()}")
    print(f"Rows removed: {rows_removed}")
    print(f"Rows remaining: {len(df_cleaned)}")
    
    return df_cleaned


def handle_null_duplicates(df):
    """
    Handle duplicates when considering NULL values
    By default, pandas treats NaN values as duplicates
    
    Args:
        df (pd.DataFrame): Input data
        
    Returns:
        pd.DataFrame: Data with NaN duplicates removed
    """
    print("\n" + "-"*60)
    print("STRATEGY 5: Remove Duplicates Including NULL Values")
    print("-"*60)
    
    initial_rows = len(df)
    # drop_duplicates considers NaN as equal to NaN
    df_cleaned = df.drop_duplicates()
    rows_removed = initial_rows - len(df_cleaned)
    
    print(f"Rows removed: {rows_removed}")
    print(f"Rows remaining: {len(df_cleaned)}")
    
    return df_cleaned


def remove_duplicates(file_path, strategy='complete', output_file=None):
    """
    Main function to handle duplicate removal
    
    Args:
        file_path (str): Path to CSV file
        strategy (str): Strategy to use
        output_file (str): Path to save cleaned data
    """
    
    print("\n" + "="*60)
    print("STEP 3: REMOVING DUPLICATES")
    print("="*60)
    
    df = load_data(file_path)
    if df is None:
        return None
    
    print("\nInitial duplicate report:")
    dup_report = get_duplicate_report(df)
    print(f"Total duplicate rows: {dup_report['total_duplicate_rows']}")
    print(f"Percentage: {dup_report['duplicate_rows_percentage']}%")
    
    # Apply selected strategy
    if strategy == 'complete':
        df_cleaned = remove_complete_duplicates(df)
    
    elif strategy == 'subset':
        # Determine key columns (usually ID columns or identifiers)
        print("\nAuto-detecting key columns...")
        key_cols = [col for col in df.columns if 'id' in col.lower() or 'ID' in col]
        if not key_cols:
            key_cols = list(df.columns[:3])  # Use first 3 columns as default
        print(f"Using columns: {key_cols}")
        df_cleaned = remove_duplicates_subset(df, subset_columns=key_cols)
    
    elif strategy == 'identify':
        duplicates = identify_duplicate_rows(df)
        df_cleaned = df  # Don't modify for identification
    
    else:
        df_cleaned = remove_complete_duplicates(df)
    
    # Final report
    print("\n" + "="*60)
    print("FINAL DUPLICATE REPORT")
    print("="*60)
    final_report = get_duplicate_report(df_cleaned)
    print(f"Total duplicate rows: {final_report['total_duplicate_rows']}")
    print(f"Percentage: {final_report['duplicate_rows_percentage']}%")
    
    if output_file:
        save_data(df_cleaned, output_file)
    
    return df_cleaned


if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        file_path = "../data/sample_data.csv"
        output_file = "../output/cleaned_no_duplicates.csv"
    
    df = remove_duplicates(file_path, strategy='complete', output_file=output_file)
    print("\n✓ Duplicate removal complete!")
