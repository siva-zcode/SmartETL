from sqlalchemy import create_engine

def get_connection():
    user = "root"
    password = "root"
    host = "localhost"
    database = "smartetl"

    engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}/{database}")
    return engine