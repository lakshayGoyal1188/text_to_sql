def run_with_retry(question, engine, schema, max_retries=2):
    from llm.prompt import build_prompt
    from llm.model import generate_sql
    from db.executor import execute_querry

    error = None

    for _ in range(max_retries):
        prompt = build_prompt(question, schema, error)
        sql = generate_sql(prompt)

        try:
            return execute_querry(engine, sql)
        except Exception as e:
            error = str(e)

    return "Failed after retires"