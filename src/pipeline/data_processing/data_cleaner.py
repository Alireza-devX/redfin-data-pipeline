import pandas as pd
from utils import log, ConfigManager


def clean_data(df: pd.DataFrame, config: ConfigManager) -> pd.DataFrame:
    """
    Cleans, transforms, and pre-processes the raw Redfin housing market data.
    """
    
    config = config.params['data_processing']
    initial_memory_usage = df.memory_usage(deep=True).sum() / 1024**2

    log("Starting data cleaning and transformation",
        level="info", bold=True, end="\n")

    log("1. Standardizing column names lowercase and remove spaces", level="info")
    df.columns = df.columns.str.lower().str.replace(' ', '_')

    log("2. Converting data types", level="info")
    date_cols = config['date_columns']

    for col in date_cols:

        df[col] = pd.to_datetime(df[col], errors='coerce')
        
    bool_col= config['bool_columns']
    
    if bool_col in df.columns:
        df[bool_col] = (df[bool_col] == 't')

    log("3. Converting object columns to category", level="info")
    for col in config['categorical_columns']:
        if col in df.columns:
            df[col] = df[col].astype('category')

    log("4. Cleaning region/zip code columns", level="info")
    if 'region' in df.columns:
        df['zip_code'] = df['region'].str.replace('Zip Code: ', '').str.strip()

    log("5. Dropping unnecessary columns", level="info")

    existing_cols_to_drop = [
        col for col in config['static_columns_to_drop'] if col in df.columns]
    df = df.drop(columns=existing_cols_to_drop)

    log("6. Handling missing values", level="info", end="\n")
    missing_percentage = df.isnull().sum() / len(df) * 100
    cols_to_drop_high_missing = missing_percentage[missing_percentage >
                                                   config["missing_value_threshold"]].index.tolist()
    df = df.drop(columns=cols_to_drop_high_missing)
    missing_value = config['missing_value_threshold']
    log(f"Dropped {len(cols_to_drop_high_missing)} columns with > {missing_value}% missing values.", level="important")

    cols_to_impute_existing = [
        col for col in config['numeric_columns_to_impute'] if col in df.columns]
    impute_values = df[cols_to_impute_existing].median()
    df.fillna(impute_values, inplace=True)

    log(f"Imputed missing values for {len(cols_to_impute_existing)} key numeric columns.",
        level="important", end="\n")
    
    final_memory_usage = df.memory_usage(deep=True).sum() / 1024**2
    
    if initial_memory_usage > 0:
        reduction_percentage = (1 - (final_memory_usage / initial_memory_usage)) * 100
        log(f"Memory usage optimized.", level="success", bold=True,end="\n")
        log(f"Initial size: {initial_memory_usage:.2f} MB", level="info")
        log(f"Final size: {final_memory_usage:.2f} MB", level="info",end="\n")
        log(f"Reduction: {reduction_percentage:.2f}%", level="important", bold=True)

    log(f"Data Cleaning Finished. Final shape: {df.shape}",
        level="success", bold=True, end="\n")
    return df
