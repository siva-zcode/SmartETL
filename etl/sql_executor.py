import pandas as pd

def run_query(engine, query: str):
    """
    Executes SQL query and returns a pandas dataframe
    """
    try:
        df = pd.read_sql(query, engine)
        return df, None
    except Exception as e:
        return None, str(e)