def build_prompt(question, schema, error=None):
    if error:
        return f"""
You are a SQL expert.

The previous SQL query failed with this error:
{error}

Fix the SQL query using ONLY the schema below.

Schema:
{schema}

Return ONLY the corrected SQL query.
DO NOT explain anything.
DO NOT return anything except SQL.
"""
    else:
        return f"""
You are a strict SQL generator.

Your task:
Convert the user question into a valid MySQL SQL query.

Rules:
- Use ONLY the given schema
- Use proper JOINs if needed
- DO NOT explain anything
- DO NOT return text
- ONLY return SQL query
- No markdown, no ```sql

Schema:
{schema}

User Question:
{question}

SQL:
"""