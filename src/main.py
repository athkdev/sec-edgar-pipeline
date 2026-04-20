from src.transform.transform_sec_data import transform_sec_data
from src.load.load_to_postgres import load_to_database
from src.extract.extract_edgar import extract_sec_filings

def run_pipeline():
    extract_sec_filings()
    data = transform_sec_data()
    load_to_database(data)

if __name__ == '__main__':
    run_pipeline()