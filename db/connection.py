from sqlalchemy import create_engine

def get_engine():
    return create_engine(r"mysql+pymysql://root:Lakshay%401188@localhost:3306/text_to_sql_3")
