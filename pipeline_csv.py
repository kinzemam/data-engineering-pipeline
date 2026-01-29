import logging

logging.basicConfig(
    level=logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

import pandas as pd
import sqlite3, json
 
with open("config.json") as f:
    config = json.load(f)

def load_data(path):
    logger.info(f'Loading CSV data from {path}')
    df = pd.read_csv(path)
    logger.info(f'Loaded {len(df)} records')
    return df

def load_json(path):
    logger.info(f'Loading JSON data from {path}')
    df = pd.read_json(path)
    logger.info(f'Loaded {len(df)} records')

    return df

def map_schema(df):
    column_map = {
        "order_id":"ord_id",
        "cust_id": "cust_id",
        "amount": "ord_amt",
        "cat": "prd_cat",
        "date": "ord_date",
        "time": "ord_time"
    
    }
    df = df.rename(columns = column_map)
    return df

def clean_data(df):
    before = len(df)
    df = df.dropna()
    after = len(df)
    logger.info(f'Cleaned data {after - before} rows removed')
    return df

def transform_data(df):
    logger.info(f'Applying business transformations')
    df = df.copy()
    df['amount_bucket']='low'
    df.loc[df.ord_amt<100, 'amount_bucket'] = 'low'
    df.loc[(df.ord_amt>=100), 'amount_bucket'] = 'med'
    df.loc[df.ord_amt>=500, 'amount_bucket'] = 'high'
    return df

def load_to_db(df, db_path = config['database']):
    logger.info('Loading data to database')
    conn = sqlite3.connect(db_path)
    df.to_sql("orders", conn, if_exists="replace", index = False)
    conn.close()
    logger.info("database load complete")

def run_pipeline():
    logger.info("Pipeline Started")
    df = load_data(config["input_csv"])
    df = clean_data(df)
    df = transform_data(df)
    load_to_db(df)
    logger.info("Pipeline completed sucessfully")
    
if __name__== "__main__":
    run_pipeline()