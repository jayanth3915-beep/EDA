"""
Demo: showcase missing/duplicate/outlier handling

Creates a small DataFrame with intentional issues and runs
the cleaning functions to demonstrate their effects.
"""
import pandas as pd
from pathlib import Path
import importlib.util

from utils import save_data

def import_script(name):
    spec = importlib.util.spec_from_file_location(name, f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

step01 = import_script('01_data_exploration')
step02 = import_script('02_handle_missing_values')
step03 = import_script('03_remove_duplicates')
step04 = import_script('04_standardization')
step05 = import_script('05_outlier_detection')


def make_demo_df():
    data = {
        'Transaction ID': [1,2,3,4,4,5,6],
        'Date': ['2023-01-01','2023-01-02','','2023-01-04','2023-01-04','2023-01-05','2023-01-06'],
        'Customer ID': ['C1','C2','C3','C4','C4','C5','C6'],
        'Gender': ['Male','', 'Female','Male','Male','Female','Female'],
        'Age': [30, 25, 200, 40, 40, 35, 1000],
        'Product Category': ['Clothing','Clothing','Beauty','Electronics','Electronics','Beauty','Beauty'],
        'Quantity': [1,2,1,1,1,2,1],
        'Price per Unit':[50,50,30,500,500,30,30],
        'Total Amount':[50,100,30,500,500,60,30]
    }
    return pd.DataFrame(data)


def run_demo():
    df = make_demo_df()
    print('\n=== ORIGINAL DEMO DATA ===')
    print(df)

    print('\n=== EXPLORATION ===')
    step01.explore_data_from_df = getattr(step01, 'explore_data_from_df', None)
    print(df.describe(include='all'))

    print('\n=== MISSING VALUE HANDLING ===')
    df_missing = step02.handle_missing_values(df, strategy='all')
    print(df_missing)

    print('\n=== DUPLICATE REMOVAL ===')
    df_dedup = step03.remove_complete_duplicates(df_missing)
    print(df_dedup)

    print('\n=== STANDARDIZATION ===')
    df_std = step04.trim_whitespace(df_dedup)
    df_std = step04.standardize_column_names(df_std)
    df_std = step04.standardize_text_case(df_std, case='lower')
    df_std = step04.replace_special_values(df_std)
    print(df_std)

    print('\n=== OUTLIER HANDLING (cap) ===')
    numeric_cols = df_std.select_dtypes(include=['number']).columns.tolist()
    if numeric_cols:
        df_out = step05.cap_outliers_iqr(df_std, numeric_cols[0])
        print(df_out)

    # Save demo output
    out = Path('..') / 'output' / 'demo_cleaned.csv'
    save_data(df_out, str(out))


if __name__ == '__main__':
    run_demo()
