import pandas as pd
import sqlite3, json

with open("config.json") as f:
    config = json.load(f)

def load_data(path):
    df = pd.read_csv(path)
    return df

def load_json(path):
    df = pd.read_json(path)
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
    df = df.dropna()
    return df

def transform_data(df):
    df = df.copy()
    df['amount_bucket']='low'
    df.loc[df.ord_amt<100, 'amount_bucket'] = 'low'
    df.loc[(df.ord_amt>=100), 'amount_bucket'] = 'med'
    df.loc[df.ord_amt>=500, 'amount_bucket'] = 'high'
    return df
def load_to_db(df, db_path = config['database']):
    conn = sqlite3.connect(db_path)
    df.to_sql("orders", conn, if_exists="replace", index = False)
    conn.close()
def run_pipeline():
    df = load_json(config['input_json'])
    df = map_schema(df)
    df = clean_data(df)
    df = transform_data(df)
    load_to_db(df)
    print("Pipeline completed sucessfully")
if __name__== "__main__":
    run_pipeline()