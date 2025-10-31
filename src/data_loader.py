import pandas as pd

def load_data(file_path: str, separator: str = "\t") -> pd.DataFrame:
    """
    Load data from a specified file path into a pandas DataFrame.

    Parameters:
    - file_path (str): The path to the data file.
    - separator (str): The delimiter used in the data file. Default is tab character.

    Returns:
    - pd.DataFrame: The loaded data as a pandas DataFrame.
    """
    try:
        print(f"Loading data from {file_path}...")
        df= pd.read_csv(file_path,sep=separator)
        print(f"Data loaded successfully with {df.shape[0]} rows and {df.shape[1]} columns.")
        return df
    except FileNotFoundError:
        print(f"Error: The file at {file_path} was not found.")
        return None
    except Exception as e:
        print(f"An error occurred while loading data: {e}")
        return None