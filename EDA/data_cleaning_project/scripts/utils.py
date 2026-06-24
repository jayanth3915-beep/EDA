"""
Utility functions for data cleaning
These helper functions are used across multiple cleaning modules
"""

import pandas as pd
import numpy as np
from pathlib import Path


def load_data(file_path):
    """
    Load CSV data from file
    
    Args:
        file_path (str): Path to CSV file
        
    Returns:
        pd.DataFrame: Loaded data
    """
    try:
        df = pd.read_csv(file_path)
        print(f"✓ Data loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")
        return df
    except FileNotFoundError:
        print(f"✗ File not found: {file_path}")
        return None
    except Exception as e:
        print(f"✗ Error loading file: {e}")
        return None


def save_data(df, output_path):
    """
    Save cleaned data to CSV
    
    Args:
        df (pd.DataFrame): Data to save
        output_path (str): Output file path
    """
    try:
        df.to_csv(output_path, index=False)
        print(f"✓ Data saved to: {output_path}")
    except Exception as e:
        print(f"✗ Error saving file: {e}")


def get_data_info(df):
    """
    Print comprehensive data information
    
    Args:
        df (pd.DataFrame): Data to analyze
    """
    print("\n" + "="*60)
    print("DATA OVERVIEW")
    print("="*60)
    print(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nMemory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    print("\n" + "-"*60)
    print("First few rows:")
    print(df.head())
    print("-"*60)


def get_missing_data_report(df):
    """
    Generate missing data report
    
    Args:
        df (pd.DataFrame): Data to analyze
        
    Returns:
        pd.DataFrame: Missing data summary
    """
    missing_data = pd.DataFrame({
        'Column': df.columns,
        'Missing_Count': df.isnull().sum().values,
        'Missing_Percentage': (df.isnull().sum().values / len(df) * 100).round(2)
    })
    missing_data = missing_data[missing_data['Missing_Count'] > 0].sort_values(
        'Missing_Percentage', ascending=False
    )
    return missing_data


def get_duplicate_report(df):
    """
    Generate duplicate records report
    
    Args:
        df (pd.DataFrame): Data to analyze
        
    Returns:
        dict: Duplicate statistics
    """
    total_duplicates = df.duplicated().sum()
    duplicate_columns = {}
    
    for col in df.columns:
        col_duplicates = df[col].duplicated().sum()
        if col_duplicates > 0:
            duplicate_columns[col] = col_duplicates
    
    return {
        'total_duplicate_rows': total_duplicates,
        'duplicate_rows_percentage': round(total_duplicates / len(df) * 100, 2),
        'columns_with_duplicates': duplicate_columns
    }
