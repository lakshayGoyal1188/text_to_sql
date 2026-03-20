import pandas as pd

def execute_querry(engine, query):
    return pd.read_sql(query, engine)