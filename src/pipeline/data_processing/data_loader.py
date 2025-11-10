from typing import Union
from pathlib import Path
from utils import log, LoadingLog, ConfigManager
import pandas as pd


def load_data(config: ConfigManager) -> Union[pd.DataFrame, None]:
    """
    Load data from a specified file path into a pandas DataFrame.

    Returns:
    - pd.DataFrame: The loaded data as a pandas DataFrame.
    """
    file_path = config.raw_data_path
    separator = config.params['data_processing']['separator']
    relative_path = Path(file_path).relative_to(config.project_root)
    try:

        loading = LoadingLog(f"Loading data from {relative_path}")
        df = pd.read_csv(file_path, sep=separator)
        loading.stop()

        log(f"Data loaded successfully with {df.shape[0]} rows and {df.shape[1]} columns.",
            level="success", end="\n")

        return df

    except FileNotFoundError:
        log(f"The file at {relative_path} was not found.",
            level="error", bold=True)
        return None
    except Exception as e:
        log(f"An error occurred while loading data: {e}",
            level="error", bold=True)
        return None
