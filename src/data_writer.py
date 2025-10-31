import pandas as pd 
import os

def save_data(df: pd.DataFrame, output_path: str):

    """
    Saves a DataFrame to a specified path in Parquet format.

    Args:
        df (pd.DataFrame): The DataFrame to save.
        output_path (str): The path where the file will be saved.
    """

    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        print(f"Saving data to {output_path}...")

        df.to_parquet(output_path, index=False)
        print("Data saved successfully.")
    except Exception as e:
        print(f"An error occurred while saving data: {e}")
