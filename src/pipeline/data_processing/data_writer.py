import pandas as pd 
from src.utils import log, LoadingLog
import os

def save_data(df: pd.DataFrame, output_path: str) -> bool:

    """
    Saves a DataFrame to a specified path in Parquet format.

    Returns:
        bool: True if saving was successful, False otherwise.
    """

    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        loading = LoadingLog(f"Saving data to {output_path}")
        df.to_parquet(output_path, index=False)
        loading.stop()
        
        log("Data saved successfully.", level="success" ,end="\n")
        return True
    except Exception as e:
        log(f"An error occurred while saving data: {e}", level="error", bold=True)
        return False
