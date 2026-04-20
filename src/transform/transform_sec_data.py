import os
import json
from dotenv import load_dotenv

load_dotenv()

user_agent = os.getenv('USER_AGENT')
cik_number = os.getenv('CIK_NUMBER')

file_path = os.path.join('s3-bucket/raw', f'{cik_number}.json')

def transform_sec_data():
    metrics_to_track = ['AccruedIncome', 'Assets', 'Liabilities', 'Equity', 'InsuranceRevenue']

    if not os.path.exists(file_path):
        print(f'{file_path} does not exist. Please run the extract_edgar.py script first.')
        exit(1)

    with open(file_path, 'r') as f:
        raw_data = json.load(f)

    final_records = []
    for metric in metrics_to_track:
        if metric in raw_data['facts']['ifrs-full']:
            historical_data = raw_data['facts']['ifrs-full'][metric]['units']['CAD']

            for entry in historical_data:
                record = {
                    "year": entry.get('fy'),
                    "metric": metric,
                    "value": entry.get('val'),
                    "end_date": entry.get('end'),
                    "form": entry.get('form'),
                    'accn': entry.get('accn'),
                    'cik': os.getenv('CIK_NUMBER'),
                }

                final_records.append(record)

    return final_records

# if __name__ == '__main__':
#     final_records = transform_sec_data()
#     print(final_records)