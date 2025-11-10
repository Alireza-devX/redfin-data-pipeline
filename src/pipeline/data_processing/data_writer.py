from pathlib import Path
import pandas as pd 
from utils import log, LoadingLog,ConfigManager
import os


def save_data(df: pd.DataFrame, config: ConfigManager) -> bool:

    """
    Saves a DataFrame to a specified path in Parquet format.

    Returns:
        bool: True if saving was successful, False otherwise.
    """
    output_path = config.processed_data_path
    relative_path = Path(output_path).relative_to(config.project_root)

    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        loading = LoadingLog(f"Saving data to {relative_path}")
        df.to_parquet(output_path, index=False)
        loading.stop()
        
        log("Data saved successfully.", level="success" ,end="\n")
        return True
    except Exception as e:
        log(f"An error occurred while saving data: {e}", level="error", bold=True)
        return False
