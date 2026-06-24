"""
Step 5: OUTLIER DETECTION & HANDLING
Purpose: Identify and handle outliers that may skew analysis or model performance

Methods:
1. IQR (Interquartile Range) Method
2. Z-Score Method
3. Modified Z-Score Method
4. Isolation Forest (ML-based)
5. Visual inspection with statistical bounds
"""

import pandas as pd
import numpy as np
from scipy import stats
import sys
from utils import load_data, save_data


def detect_outliers_iqr(df, column, iqr_multiplier=1.5):
    """
    Detect outliers using Interquartile Range (IQR) method
    
    Formula:
    - Q1 = 25th percentile
    - Q3 = 75th percentile
    - IQR = Q3 - Q1
    - Lower bound = Q1 - (iqr_multiplier * IQR)
    - Upper bound = Q3 + (iqr_multiplier * IQR)
    
    Args:
        df (pd.DataFrame): Input data
        column (str): Column to analyze
        iqr_multiplier (float): IQR multiplier (1.5 standard, 3.0 extreme)
        
    Returns:
        dict: Statistics and outlier information
    """
    if not pd.api.types.is_numeric_dtype(df[column]):
        return None
    
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - (iqr_multiplier * IQR)
    upper_bound = Q3 + (iqr_multiplier * IQR)
    
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    
    return {
        'method': 'IQR',
        'column': column,
        'Q1': Q1,
        'Q3': Q3,
        'IQR': IQR,
        'lower_bound': lower_bound,
        'upper_bound': upper_bound,
        'outlier_count': len(outliers),
        'outlier_percentage': (len(outliers) / len(df)) * 100,
        'outlier_indices': outliers.index.tolist()
    }


def detect_outliers_zscore(df, column, threshold=3):
    """
    Detect outliers using Z-Score method
    
    Formula: Z-score = (X - mean) / std_dev
    Values with |Z-score| > threshold are considered outliers
    
    Common thresholds:
    - 2: ~5% of normal data
    - 3: ~0.3% of normal data
    
    Args:
        df (pd.DataFrame): Input data
        column (str): Column to analyze
        threshold (float): Z-score threshold
        
    Returns:
        dict: Statistics and outlier information
    """
    if not pd.api.types.is_numeric_dtype(df[column]):
        return None
    
    z_scores = np.abs(stats.zscore(df[column].dropna()))
    outliers_mask = z_scores > threshold
    
    return {
        'method': 'Z-Score',
        'column': column,
        'mean': df[column].mean(),
        'std_dev': df[column].std(),
        'threshold': threshold,
        'outlier_count': outliers_mask.sum(),
        'outlier_percentage': (outliers_mask.sum() / len(df)) * 100,
        'z_scores': z_scores
    }


def detect_outliers_modified_zscore(df, column, threshold=3.5):
    """
    Detect outliers using Modified Z-Score method
    More robust for small datasets and non-normal distributions
    
    Formula: Modified Z-score = 0.6745 * (X - median) / MAD
    Where MAD = Median Absolute Deviation
    
    Args:
        df (pd.DataFrame): Input data
        column (str): Column to analyze
        threshold (float): Modified Z-score threshold
        
    Returns:
        dict: Statistics and outlier information
    """
    if not pd.api.types.is_numeric_dtype(df[column]):
        return None
    
    median = df[column].median()
    mad = np.median(np.abs(df[column] - median))
    
    modified_z_scores = 0.6745 * (df[column] - median) / mad if mad != 0 else np.zeros(len(df[column]))
    outliers_mask = np.abs(modified_z_scores) > threshold
    
    return {
        'method': 'Modified Z-Score',
        'column': column,
        'median': median,
        'MAD': mad,
        'threshold': threshold,
        'outlier_count': outliers_mask.sum(),
        'outlier_percentage': (outliers_mask.sum() / len(df)) * 100
    }


def display_outlier_info(outlier_stats):
    """
    Display outlier detection results
    
    Args:
        outlier_stats (dict): Outlier statistics
    """
    print("\n" + "-"*60)
    print(f"Column: {outlier_stats['column']}")
    print(f"Method: {outlier_stats['method']}")
    print("-"*60)
    
    for key, value in outlier_stats.items():
        if key not in ['column', 'method', 'outlier_indices', 'z_scores']:
            if isinstance(value, float):
                print(f"  {key}: {value:.4f}")
            else:
                print(f"  {key}: {value}")


def remove_outliers_iqr(df, column, iqr_multiplier=1.5):
    """
    Remove outliers based on IQR method
    
    Args:
        df (pd.DataFrame): Input data
        column (str): Column to analyze
        iqr_multiplier (float): IQR multiplier
        
    Returns:
        pd.DataFrame: Data without outliers
    """
    print("\n" + "-"*60)
    print(f"STRATEGY 1: Remove Outliers Using IQR ({column})")
    print("-"*60)
    
    stats_dict = detect_outliers_iqr(df, column, iqr_multiplier)
    
    if stats_dict is None:
        print(f"✗ Column {column} is not numeric")
        return df
    
    display_outlier_info(stats_dict)
    
    initial_rows = len(df)
    Q1 = stats_dict['Q1']
    Q3 = stats_dict['Q3']
    IQR = stats_dict['IQR']
    
    lower_bound = Q1 - (iqr_multiplier * IQR)
    upper_bound = Q3 + (iqr_multiplier * IQR)
    
    df_cleaned = df[(df[column] >= lower_bound) & (df[column] <= upper_bound)]
    
    rows_removed = initial_rows - len(df_cleaned)
    print(f"\nRows removed: {rows_removed} ({rows_removed/initial_rows*100:.2f}%)")
    
    return df_cleaned


def cap_outliers_iqr(df, column, iqr_multiplier=1.5):
    """
    Cap (winsorize) outliers instead of removing them
    
    Args:
        df (pd.DataFrame): Input data
        column (str): Column to analyze
        iqr_multiplier (float): IQR multiplier
        
    Returns:
        pd.DataFrame: Data with capped outliers
    """
    print("\n" + "-"*60)
    print(f"STRATEGY 2: Cap Outliers Using IQR ({column})")
    print("-"*60)
    
    stats_dict = detect_outliers_iqr(df, column, iqr_multiplier)
    
    if stats_dict is None:
        print(f"✗ Column {column} is not numeric")
        return df
    
    display_outlier_info(stats_dict)
    
    df_cleaned = df.copy()
    lower_bound = stats_dict['lower_bound']
    upper_bound = stats_dict['upper_bound']
    
    values_capped = 0
    values_capped += (df_cleaned[column] < lower_bound).sum()
    values_capped += (df_cleaned[column] > upper_bound).sum()
    
    df_cleaned[column] = df_cleaned[column].clip(lower_bound, upper_bound)
    
    print(f"Values capped: {values_capped}")
    
    return df_cleaned


def flag_outliers(df, column, iqr_multiplier=1.5):
    """
    Flag outliers without removing or modifying them
    Adds a new column indicating outliers
    
    Args:
        df (pd.DataFrame): Input data
        column (str): Column to analyze
        iqr_multiplier (float): IQR multiplier
        
    Returns:
        pd.DataFrame: Data with outlier flag column
    """
    print("\n" + "-"*60)
    print(f"STRATEGY 3: Flag Outliers ({column})")
    print("-"*60)
    
    stats_dict = detect_outliers_iqr(df, column, iqr_multiplier)
    
    if stats_dict is None:
        print(f"✗ Column {column} is not numeric")
        return df
    
    display_outlier_info(stats_dict)
    
    df_cleaned = df.copy()
    lower_bound = stats_dict['lower_bound']
    upper_bound = stats_dict['upper_bound']
    
    flag_column = f"{column}_is_outlier"
    df_cleaned[flag_column] = (df_cleaned[column] < lower_bound) | (df_cleaned[column] > upper_bound)
    
    outlier_count = df_cleaned[flag_column].sum()
    print(f"\n✓ Added column '{flag_column}' with {outlier_count} outliers flagged")
    
    return df_cleaned


def detect_outliers(file_path, output_file=None):
    """
    Main function to demonstrate outlier detection
    
    Args:
        file_path (str): Path to CSV file
        output_file (str): Path to save cleaned data
    """
    
    print("\n" + "="*60)
    print("STEP 5: OUTLIER DETECTION & HANDLING")
    print("="*60)
    
    df = load_data(file_path)
    if df is None:
        return None
    
    # Find numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if not numeric_cols:
        print("No numeric columns found for outlier detection")
        return df
    
    print(f"\nNumeric columns found: {numeric_cols}")
    print(f"Analyzing first column: {numeric_cols[0]}")
    
    # Detect outliers using multiple methods
    col = numeric_cols[0]
    
    print("\n" + "="*60)
    print("OUTLIER DETECTION METHODS")
    print("="*60)
    
    # Method 1: IQR
    iqr_stats = detect_outliers_iqr(df, col)
    display_outlier_info(iqr_stats)
    
    # Method 2: Z-Score
    print("\n")
    zscore_stats = detect_outliers_zscore(df, col)
    display_outlier_info(zscore_stats)
    
    # Method 3: Modified Z-Score
    print("\n")
    mod_zscore_stats = detect_outliers_modified_zscore(df, col)
    display_outlier_info(mod_zscore_stats)
    
    # Apply handling strategy
    print("\n" + "="*60)
    print("APPLYING OUTLIER HANDLING")
    print("="*60)
    
    # Strategy: Cap outliers (preserves data)
    df_cleaned = cap_outliers_iqr(df, col)
    
    if output_file:
        save_data(df_cleaned, output_file)
    
    return df_cleaned


if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        file_path = "../data/sample_data.csv"
        output_file = "../output/cleaned_outliers_handled.csv"
    
    df = detect_outliers(file_path, output_file)
    print("\n✓ Outlier detection complete!")
