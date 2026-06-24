"""
Step 4: STANDARDIZATION & FORMATTING
Purpose: Ensure consistency in data format, units, and values

Common standardization tasks:
1. Consistent casing (uppercase, lowercase, title case)
2. Whitespace trimming
3. Unit conversion
4. Date/time format standardization
5. Number formatting
6. String type corrections
"""

import pandas as pd
import numpy as np
from datetime import datetime
import sys
from utils import load_data, save_data


def standardize_text_case(df, columns=None, case='lower'):
    """
    Standardize text casing in columns
    
    Args:
        df (pd.DataFrame): Input data
        columns (list): Columns to standardize, or None for all object columns
        case (str): 'lower', 'upper', or 'title'
        
    Returns:
        pd.DataFrame: Standardized data
    """
    print("\n" + "-"*60)
    print(f"STRATEGY 1: Standardize Text Case ({case.upper()})")
    print("-"*60)
    
    df_cleaned = df.copy()
    
    if columns is None:
        columns = df_cleaned.select_dtypes(include=['object']).columns.tolist()
    
    for col in columns:
        if col in df_cleaned.columns and df_cleaned[col].dtype == 'object':
            if case == 'lower':
                df_cleaned[col] = df_cleaned[col].str.lower()
            elif case == 'upper':
                df_cleaned[col] = df_cleaned[col].str.upper()
            elif case == 'title':
                df_cleaned[col] = df_cleaned[col].str.title()
            print(f"✓ {col}: Converted to {case}")
    
    return df_cleaned


def trim_whitespace(df, columns=None):
    """
    Remove leading and trailing whitespace
    
    Args:
        df (pd.DataFrame): Input data
        columns (list): Columns to trim, or None for all object columns
        
    Returns:
        pd.DataFrame: Trimmed data
    """
    print("\n" + "-"*60)
    print("STRATEGY 2: Trim Whitespace")
    print("-"*60)
    
    df_cleaned = df.copy()
    
    if columns is None:
        columns = df_cleaned.select_dtypes(include=['object']).columns.tolist()
    
    for col in columns:
        if col in df_cleaned.columns and df_cleaned[col].dtype == 'object':
            initial_spaces = df_cleaned[col].str.len().sum()
            df_cleaned[col] = df_cleaned[col].str.strip()
            final_spaces = df_cleaned[col].str.len().sum()
            print(f"✓ {col}: Removed {initial_spaces - final_spaces} characters")
    
    return df_cleaned


def standardize_column_names(df):
    """
    Standardize column names:
    - Convert to lowercase
    - Replace spaces with underscores
    - Remove special characters
    
    Args:
        df (pd.DataFrame): Input data
        
    Returns:
        pd.DataFrame: Data with standardized column names
    """
    print("\n" + "-"*60)
    print("STRATEGY 3: Standardize Column Names")
    print("-"*60)
    
    df_cleaned = df.copy()
    
    new_columns = {}
    for col in df_cleaned.columns:
        # Convert to lowercase
        new_col = col.lower()
        # Replace spaces with underscores
        new_col = new_col.replace(' ', '_')
        # Remove special characters (keep alphanumeric, underscore, hyphen)
        new_col = ''.join(c if c.isalnum() or c in '_-' else '' for c in new_col)
        new_columns[col] = new_col
    
    df_cleaned.rename(columns=new_columns, inplace=True)
    
    print("Column name changes:")
    for old, new in new_columns.items():
        if old != new:
            print(f"  '{old}' → '{new}'")
    
    return df_cleaned


def standardize_dates(df, columns=None, format='%Y-%m-%d'):
    """
    Convert date columns to consistent format
    
    Args:
        df (pd.DataFrame): Input data
        columns (list): Date columns to standardize
        format (str): Target date format
        
    Returns:
        pd.DataFrame: Standardized data
    """
    print("\n" + "-"*60)
    print(f"STRATEGY 4: Standardize Date Format")
    print("-"*60)
    
    df_cleaned = df.copy()
    
    if columns is None:
        # Try to auto-detect date columns
        columns = []
        for col in df_cleaned.columns:
            if 'date' in col.lower() or 'time' in col.lower():
                columns.append(col)
    
    if not columns:
        print("No date columns specified or detected")
        return df_cleaned
    
    for col in columns:
        if col in df_cleaned.columns:
            try:
                df_cleaned[col] = pd.to_datetime(df_cleaned[col])
                df_cleaned[col] = df_cleaned[col].dt.strftime(format)
                print(f"✓ {col}: Converted to format {format}")
            except Exception as e:
                print(f"✗ {col}: Could not convert - {e}")
    
    return df_cleaned


def replace_special_values(df, replacements=None):
    """
    Replace special/inconsistent values with standard ones
    Example: 'N/A', 'NA', 'n/a', '-', 'null' → None
    
    Args:
        df (pd.DataFrame): Input data
        replacements (dict): Dict of {old_value: new_value}
        
    Returns:
        pd.DataFrame: Cleaned data
    """
    print("\n" + "-"*60)
    print("STRATEGY 5: Replace Special Values")
    print("-"*60)
    
    if replacements is None:
        replacements = {
            'N/A': np.nan,
            'NA': np.nan,
            'n/a': np.nan,
            'null': np.nan,
            '-': np.nan,
            'None': np.nan,
            '': np.nan
        }
    
    df_cleaned = df.copy()
    
    for old_val, new_val in replacements.items():
        replaced_count = 0
        for col in df_cleaned.columns:
            mask = df_cleaned[col] == old_val
            replaced_count += mask.sum()
            df_cleaned.loc[mask, col] = new_val
        
        if replaced_count > 0:
            print(f"✓ Replaced '{old_val}' with {new_val}: {replaced_count} occurrences")
    
    return df_cleaned


def standardize_numeric_format(df, columns=None, decimal_places=2):
    """
    Standardize numeric formatting (decimal places, precision)
    
    Args:
        df (pd.DataFrame): Input data
        columns (list): Numeric columns to standardize
        decimal_places (int): Number of decimal places to keep
        
    Returns:
        pd.DataFrame: Standardized data
    """
    print("\n" + "-"*60)
    print(f"STRATEGY 6: Standardize Numeric Format ({decimal_places} decimal places)")
    print("-"*60)
    
    df_cleaned = df.copy()
    
    if columns is None:
        columns = df_cleaned.select_dtypes(include=[np.number]).columns.tolist()
    
    for col in columns:
        if col in df_cleaned.columns and pd.api.types.is_numeric_dtype(df_cleaned[col]):
            df_cleaned[col] = df_cleaned[col].round(decimal_places)
            print(f"✓ {col}: Rounded to {decimal_places} decimal places")
    
    return df_cleaned


def standardize_data(file_path, output_file=None):
    """
    Main function to demonstrate data standardization
    
    Args:
        file_path (str): Path to CSV file
        output_file (str): Path to save cleaned data
    """
    
    print("\n" + "="*60)
    print("STEP 4: STANDARDIZATION & FORMATTING")
    print("="*60)
    
    df = load_data(file_path)
    if df is None:
        return None
    
    print("\nOriginal data sample:")
    print(df.head())
    
    # Apply standardization strategies
    df_cleaned = trim_whitespace(df)
    df_cleaned = standardize_column_names(df_cleaned)
    df_cleaned = standardize_text_case(df_cleaned, case='lower')
    df_cleaned = replace_special_values(df_cleaned)
    df_cleaned = standardize_numeric_format(df_cleaned)
    
    print("\n" + "="*60)
    print("STANDARDIZED DATA SAMPLE")
    print("="*60)
    print(df_cleaned.head())
    
    if output_file:
        save_data(df_cleaned, output_file)
    
    return df_cleaned


if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        file_path = "../data/sample_data.csv"
        output_file = "../output/cleaned_standardized.csv"
    
    df = standardize_data(file_path, output_file)
    print("\n✓ Standardization complete!")
