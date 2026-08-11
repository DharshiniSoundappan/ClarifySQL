import os
import psycopg2
from google import genai
from dotenv import load_dotenv
from engine import call_gemini_with_retry  # <--- Import helper function

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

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

    # Wrapped with call_gemini_with_retry
    response = call_gemini_with_retry(
        client.models.generate_content,
        model="gemini-2.0-flash",
        contents=user_content,
        config={"system_instruction": sys_prompt, "temperature": 0.2}
    )
    return response.text