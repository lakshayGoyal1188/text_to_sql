from db.connection import get_engine
from db.schema import get_schema
from core.retry import run_with_retry

def ask(question):
    engine = get_engine()
    schema = get_schema(engine)

    result = run_with_retry(question, engine, schema)
    return result
