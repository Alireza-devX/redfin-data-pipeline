
from pipeline.data_processing import load_data, clean_data, save_data
from utils.logger import log
from utils.config import ConfigManager



def run_pipeline():
    """
    Executes the full ETL data pipeline.
    """
    config= ConfigManager()
    if not config:
        log("config loading failure.", level="error", bold=True)
        return
    
    log("[START] ETL Pipeline", level="info", bold=True, end="\n")
    
    raw_df = load_data(config=config)
    
    if raw_df is None:
        log("ETL Pipeline terminated due to data loading failure.", level="error", bold=True)
        return
    

    cleaned_df = clean_data(raw_df,config=config)
        
    if cleaned_df is None:
        log("ETL Pipeline terminated due to data cleaning failure.", level="error", bold=True)
        return
    success = save_data(cleaned_df, config=config)
    
    if success:
        log("[END] ETL Pipeline Successfully", level="success", bold=True)
        
    else:
        log("ETL Pipeline failure.", level="error", bold=True)
        
            


if __name__ == "__main__":
    run_pipeline()