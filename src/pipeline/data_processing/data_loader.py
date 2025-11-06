import pandas as pd
from typing import Union 
from src.utils import log, LoadingLog

def load_data(file_path: str, separator: str = "\t") -> Union[pd.DataFrame, None]:
    """
    Load data from a specified file path into a pandas DataFrame.

    Returns:
    - pd.DataFrame: The loaded data as a pandas DataFrame.
    """
    try:
        
        loading = LoadingLog(f"Loading data from {file_path}")
        df= pd.read_csv(file_path,sep=separator)
        loading.stop()
        
        log(f"Data loaded successfully with {df.shape[0]} rows and {df.shape[1]} columns.", level="success", end="\n")
        return df
    except FileNotFoundError:
        log(f"Error: The file at {file_path} was not found.", level="error", bold=True)
        return None
    except Exception as e:
        log(f"An error occurred while loading data: {e}", level="error", bold=True)
        return None