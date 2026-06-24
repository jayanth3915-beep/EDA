import pandas as pd
import numpy as np

# Sample dataset generator - modify as needed
def create_sample_data(rows=1000):
    """Create a sample dataset with common data quality issues for practice"""
    
    np.random.seed(42)
    
    data = {
        'customer_id': np.arange(1, rows + 1),
        'customer_name': np.random.choice(['John Doe', 'jane smith', 'ROBERT Johnson', 'Mary Williams', None], rows),
        'email': np.random.choice(['john@email.com', 'JANE@EMAIL.COM', 'robert@example.com', None], rows),
        'age': np.random.choice(np.arange(18, 80), rows),
        'salary': np.random.choice(np.arange(20000, 150000, 1000), rows),
        'department': np.random.choice(['SALES', 'sales', 'Sales', 'IT', 'it', 'HR', 'hr', None], rows),
        'join_date': pd.date_range('2015-01-01', periods=rows, freq='D'),
        'performance_score': np.random.uniform(1, 10, rows),
        'phone': np.random.choice(['555-1234', '(555) 1234', '555.1234', 'N/A', None], rows),
    }
    
    df = pd.DataFrame(data)
    
    # Add some artificial issues for practice
    # Introduce missing values
    missing_indices = np.random.choice(rows, size=int(rows * 0.1), replace=False)
    for col in ['salary', 'department', 'email']:
        df.loc[missing_indices[:len(missing_indices)//3], col] = np.nan
    
    # Add duplicates
    duplicate_rows = df.sample(n=int(rows * 0.05))
    df = pd.concat([df, duplicate_rows], ignore_index=True)
    
    # Add some outliers in salary
    outlier_indices = np.random.choice(len(df), size=int(len(df) * 0.02), replace=False)
    df.loc[outlier_indices, 'salary'] = np.random.choice([500000, 50000], len(outlier_indices))
    
    return df


if __name__ == "__main__":
    # Create and save sample data
    sample_df = create_sample_data(rows=1000)
    sample_df.to_csv('sample_data.csv', index=False)
    print(f"Sample data created: {len(sample_df)} rows, {len(sample_df.columns)} columns")
    print("\nFirst few rows:")
    print(sample_df.head())
    print("\nData info:")
    print(sample_df.info())
