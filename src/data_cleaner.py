import pandas as pd 
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans and transforms the raw Redfin data.

    Args:
        df (pd.DataFrame): The raw data as a pandas DataFrame.

    Returns:
        pd.DataFrame: The cleaned and transformed data.
    """
    print("Starting data cleaning and transformation...")

    cleaned_df = df.copy()

    print("Converting 'date' columns")
    cleaned_df['period_begin'] = pd.to_datetime(cleaned_df['period_begin'])
    cleaned_df['period_end'] = pd.to_datetime(cleaned_df['period_end'])

    print("Handling missing values")

    missing_precentage = cleaned_df.isnull().sum() / len(cleaned_df) * 100
    cols_to_drop = missing_precentage[missing_precentage > 50].index
    cleaned_df = cleaned_df.drop(columns=cols_to_drop)
    print(f"Dropped {len(cols_to_drop)} columns with high missing values: {list(cols_to_drop)}")
    print("Data cleaning and transformation completed.")
    return cleaned_df

    
