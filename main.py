from db.connection import get_engine
from db.schema import get_schema
from core.retry import run_with_retry
from llm.prompt import build_prompt
from llm.model import generate_sql


def main():
    print("\n🚀 Text-to-SQL CLI (Mistral + MySQL)")
    print("Type 'exit' to quit\n")

    engine = get_engine()
    schema = get_schema(engine)

    while True:
        question = input("Ask your question: ")

        if question.lower() == "exit":
            print(" Exiting...")
            break

        print("\n Generating SQL...")

        # Step 1: Generate SQL (first attempt)
        prompt = build_prompt(question, schema)
        sql = generate_sql(prompt)

        print("\n Generated SQL:\n")
        print(sql)

        # Step 2: Run with retry
        print("\n Executing...\n")

        result = run_with_retry(question, engine, schema)

        print(" Result:\n")
        print(result)
        print("\n" + "="*50 + "\n")


if __name__ == "__main__":
    main()