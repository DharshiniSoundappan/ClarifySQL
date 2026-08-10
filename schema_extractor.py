import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="require"
    )

def extract_schema() -> str:
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        SELECT table_name, column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position;
    """
    cursor.execute(query)
    rows = cursor.fetchall()
    
    schema_dict = {}
    for table, column, dtype in rows:
        if table not in schema_dict:
            schema_dict[table] = []
        schema_dict[table].append(f"{column} ({dtype})")
    
    conn.close()
    
    schema_text = ""
    for table, cols in schema_dict.items():
        schema_text += f"Table: {table}\nColumns: {', '.join(cols)}\n\n"
    
    return schema_text