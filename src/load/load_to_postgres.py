from src.transform.transform_sec_data import transform_sec_data
from sql.queries import create_companies_table_query, create_historical_data_table_query, insert_companies_query, insert_historical_data_query

import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(os.getenv('DB_CONNECTION_STRING'))
cursor = conn.cursor()

def create_tables(cursor):
    try:
        cursor.execute(create_companies_table_query)
        cursor.execute(create_historical_data_table_query)
        conn.commit()
    except psycopg2.Error as e:
        print(f"Tables creation failed: {e}")
        conn.rollback()
        exit(1)

def insert_companies(cursor, data):
    try:
        cursor.executemany(insert_companies_query, data)
        conn.commit()
    except psycopg2.Error as e:
        print(f"Companies insertion failed: {e}")
        conn.rollback()
        exit(1)

def insert_historical_data(cursor, data):
    try:
        tuple_data = [
            (
                r['cik'], 
                r['year'], 
                r['metric'], 
                r['value'], 
                r['end_date'], 
                r['form'], 
                r['accn']
            ) for r in data
        ]
        cursor.executemany(insert_historical_data_query, tuple_data)
        conn.commit()
    except psycopg2.Error as e:
        print(f"Historical data insertion failed: {e}")
        conn.rollback()
        exit(1)

def load_to_database(data):
    create_tables(cursor)
    insert_companies(cursor, [(os.getenv('CIK_NUMBER'), os.getenv('COMPANY_NAME'), os.getenv('INDUSTRY'), os.getenv('COUNTRY'), os.getenv('CURRENCY'))])
    insert_historical_data(cursor, data)
    
    cursor.close()
    conn.close()
