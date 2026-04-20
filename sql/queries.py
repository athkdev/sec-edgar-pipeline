create_companies_table_query = '''
CREATE TABLE IF NOT EXISTS companies (
cik VARCHAR(255) PRIMARY KEY,
name VARCHAR(255) NOT NULL,
industry VARCHAR(255),
country VARCHAR(255) NOT NULL,
currency VARCHAR(255) DEFAULT 'USD',
created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
'''

create_historical_data_table_query = '''
CREATE TABLE IF NOT EXISTS historical_data (
id SERIAL PRIMARY KEY,
cik VARCHAR(255) NOT NULL REFERENCES companies(cik),
year INT NOT NULL,
metric VARCHAR(255) NOT NULL,
value DECIMAL(18, 2) NOT NULL,
end_date DATE NOT NULL,
form VARCHAR(255) NOT NULL,
accn VARCHAR(255) NOT NULL,
created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
UNIQUE (cik, year, metric, end_date)
);
'''

insert_companies_query = '''
INSERT INTO companies (cik, name, industry, country, currency) VALUES (%s, %s, %s, %s, %s) ON CONFLICT (cik) DO NOTHING;
'''

insert_historical_data_query = '''
INSERT INTO historical_data (cik, year, metric, value, end_date, form, accn) VALUES (%s, %s, %s, %s, %s, %s, %s) ON CONFLICT (cik, year, metric, end_date) DO NOTHING;
'''