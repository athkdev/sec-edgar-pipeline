import requests
import json
import os
from dotenv import load_dotenv
load_dotenv()

def extract_sec_filings():
    user_agent = os.getenv('USER_AGENT')
    cik_number = os.getenv('CIK_NUMBER')

    os.makedirs('s3-bucket/raw', exist_ok=True)
    file_path = os.path.join('s3-bucket/raw', f'{cik_number}.json')

    if not os.path.exists(file_path):
        headers = {
            'User-Agent': user_agent,
            'Accept-Encoding': 'gzip, deflate',
            'Host': 'data.sec.gov'
        }

        url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik_number}.json"

        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            data = response.json()
            with open(file_path, 'w') as f:
                json.dump(data, f, indent=4)
            print(f"Data saved to {file_path}")
        else:
            print(f"Error: {response.status_code}")
            print(response.text)
            exit(1)

    else:
        print(f'{file_path} exists already.')