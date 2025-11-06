import sys, os
sys.path.append(os.path.abspath('.')) 
from src.pipeline.data_processing import load_data, clean_data, save_data
from src.utils import log


RAW_DATA_PATH = 'data/raw/zip_code_market_tracker.tsv000'
PROCESSED_DATA_PATH = 'data/processed/redfin_cleaned.parquet'

def run_pipeline():
    """
    Executes the full ETL data pipeline.
    """
    log("[START] ETL Pipeline", level="info", bold=True, end="\n")
    
    raw_df = load_data(RAW_DATA_PATH)
    
    if raw_df is None:
        log("ETL Pipeline terminated due to data loading failure.", level="error", bold=True)
        return
    

    cleaned_df = clean_data(raw_df)
        
    if cleaned_df is None:
        log("ETL Pipeline terminated due to data cleaning failure.", level="error", bold=True)
        return
    success = save_data(cleaned_df, PROCESSED_DATA_PATH)
    
    if success:
        log("[END] ETL Pipeline Successfully", level="success", bold=True)
        
    else:
        log("ETL Pipeline failure.", level="error", bold=True)
        
            


if __name__ == "__main__":
    run_pipeline()