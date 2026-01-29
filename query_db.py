import sqlite3
import pandas as pd


def run_query(query):
    conn = sqlite3.connect("orders.db")
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

if __name__ == "__main__":
    q0 = """
    SELECT *
    FROM orders
"""
    q1 = """
    SELECT cust_id, COUNT(*) as total_orders 
    FROM orders 
    GROUP BY cust_id;
"""

    q2 = """
    SELECT amount_bucket, ROUND(AVG(ord_amt), 2) as avg_amt
    FROM orders
    GROUP BY amount_bucket;
"""

    q3 = """
    SELECT prd_cat, COUNT(*) as cat_count
    FROM orders
    GROUP BY prd_cat;
"""

    print("Q0 query result \n", run_query(q0))
    print("Q1 query result \n", run_query(q1))
    print("Q2 query result \n", run_query(q2))
    print("Q3 query result \n", run_query(q3))

