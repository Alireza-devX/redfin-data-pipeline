import pandas as pd 
from src.utils import log

# CONSTANTS
DATE_COLUMNS = ['period_begin', 'period_end', 'last_updated']
BOOL_COLUMNS = 'is_seasonally_adjusted'
STATIC_COLUMNS_TO_DROP = ['city', 'region_type_id', 'table_id', 'property_type_id','region_type','region']
NUMERIC_COLUMNS_TO_IMPUTE = ['median_sale_price', 'homes_sold', 'inventory', 'median_dom', 'avg_sale_to_list']
MISSING_VALUE_PERCENT = 40.0


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans, transforms, and pre-processes the raw Redfin housing market data.
    """

    log("Starting data cleaning and transformation",level= "info",bold=True, end="\n")
    df_clean = df.copy()
    

    log("1. Standardizing column names lowercase and remove spaces",level="info")
    df_clean.columns = df_clean.columns.str.lower().str.replace(' ', '_')


    log("2. Converting data types",level="info")

    for col in DATE_COLUMNS:
    
        datetime_series = pd.to_datetime(df_clean[col], errors='coerce')
        df_clean[col] = datetime_series.dt.date

    if BOOL_COLUMNS in df_clean.columns:
        df_clean[BOOL_COLUMNS] = (df_clean[BOOL_COLUMNS] == 't')


    log("3. Cleaning region/zip code columns",level="info")
    if 'region' in df_clean.columns:
        df_clean['zip_code'] = df_clean['region'].str.replace('Zip Code: ', '').str.strip()


    log("4. Dropping unnecessary columns",level="info")

    existing_cols_to_drop = [col for col in STATIC_COLUMNS_TO_DROP if col in df_clean.columns]
    df_clean = df_clean.drop(columns=existing_cols_to_drop)

    log("5. Handling missing values",level="info",end="\n")
    missing_percentage = df_clean.isnull().sum() / len(df_clean) * 100
    cols_to_drop_high_missing = missing_percentage[missing_percentage > MISSING_VALUE_PERCENT].index.tolist()
    df_clean = df_clean.drop(columns=cols_to_drop_high_missing)
    log(f"Dropped {len(cols_to_drop_high_missing)} columns with > {MISSING_VALUE_PERCENT}% missing values.",level="important")
    
    cols_to_impute_existing = [col for col in NUMERIC_COLUMNS_TO_IMPUTE if col in df_clean.columns]
    impute_values= df_clean[cols_to_impute_existing].median()
    df_clean.fillna(impute_values, inplace=True)

    log(f"Imputed missing values for {len(cols_to_impute_existing)} key numeric columns.",level="important",end="\n")

    log(f"Data Cleaning Finished. Final shape: {df_clean.shape}",level="success", bold=True, end="\n")
    return df_clean 

    
