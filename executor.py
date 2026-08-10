import psycopg2
import os
from engine import client
from dotenv import load_dotenv

load_dotenv()

def execute_query(sql_query: str):
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="require"
    )
    cursor = conn.cursor()
    cursor.execute(sql_query)
    
    columns = [desc[0] for desc in cursor.description]
    results = cursor.fetchall()
    
    conn.close()
    return columns, results

def synthesize_answer(user_prompt: str, columns: list, rows: list) -> str:
    data_str = f"Columns: {columns}\nRows: {rows}"
    sys_prompt = "You are a BI assistant. Summarize the database output into one clear sentence."
    user_content = f"Question: {user_prompt}\nData:\n{data_str}"

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=user_content,
        config={"system_instruction": sys_prompt, "temperature": 0.2}
    )
    return response.text