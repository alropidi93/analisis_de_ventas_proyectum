
from pymongo import MongoClient
import pandas as pd

def save_to_mongo(results, mongo_uri="mongodb://root:example@localhost:27017/", db_name="ventas_db"):
    """Save analysis results into MongoDB. 
    results is the dict returned by analyze_data().
    """
    client = MongoClient(mongo_uri)
    db = client[db_name]
    # Convert DataFrames to dict records
    db.product_by_qty.delete_many({})
    db.product_by_qty.insert_many(results['product_by_qty'].to_dict('records'))

    db.product_by_revenue.delete_many({})
    db.product_by_revenue.insert_many(results['product_by_revenue'].to_dict('records'))

    db.revenue_by_month.delete_many({})
    db.revenue_by_month.insert_many(results['revenue_by_month'].to_dict('records'))

    client.close()
