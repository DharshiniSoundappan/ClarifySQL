from schema_extractor import extract_schema
from engine import check_ambiguity, generate_sql
from executor import execute_query, synthesize_answer

def main():
    print("=" * 60)
    print(" ClarifySQL Engine - Interactive Terminal ")
    print("=" * 60)

    # 1. Ingest DB Schema
    schema_info = extract_schema()
    
    # 2. Get User Input
    user_prompt = input("\nEnter prompt (e.g., 'Show sales for new accounts'): ")

    # 3. Check Ambiguity
    print("\n Evaluating query clarity...")
    clarification = check_ambiguity(user_prompt, schema_info)

    selected_context = ""
    if clarification.is_ambiguous:
        print("\n Ambiguous Query Detected!")
        print("Please clarify your intent:")
        for idx, option in enumerate(clarification.clarification_options, 1):
            print(f"  [{idx}] {option}")
        
        choice = int(input("\nSelect option number: ")) - 1
        selected_context = clarification.clarification_options[choice]
        print(f"Selected Context: '{selected_context}'")
    else:
        print(" Query is unambiguous. Proceeding...")

    # 4. Structured SQL Generation
    print("\n Generating SQL...")
    sql_res = generate_sql(user_prompt, schema_info, selected_context)
    print(f"\nGenerated Query:\n{sql_res.sql_query}")

    # 5. Execute Query
    print("\n Executing on PostgreSQL...")
    cols, rows = execute_query(sql_res.sql_query)

    # 6. Synthesize Output
    print("\n Formatting Answer...")
    final_output = synthesize_answer(user_prompt, cols, rows)

    print("\n" + "=" * 60)
    print(f"RESULT: {final_output}")
    print("=" * 60)

if __name__ == "__main__":
    main()