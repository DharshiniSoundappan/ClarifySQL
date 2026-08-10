import os
import time
from pydantic import BaseModel, Field
from typing import List, Optional
from google import genai
from google.genai import types
from google.genai.errors import APIError
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Helper function for rate limit retry
def call_gemini_with_retry(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except APIError as e:
        if getattr(e, 'code', None) == 429 or "429" in str(e):
            time.sleep(5)  # Wait 5 seconds and retry once
            return func(*args, **kwargs)
        raise e

# Pydantic Schemas
class ClarificationResponse(BaseModel):
    is_ambiguous: bool = Field(description="True if the prompt is ambiguous or vague.")
    clarification_options: Optional[List[str]] = Field(description="List of choices for the user if ambiguous.")
    reasoning: str = Field(description="Why it is ambiguous or clear.")

class SQLResponse(BaseModel):
    sql_query: str = Field(description="Valid PostgreSQL query.")
    explanation: str = Field(description="Explanation of what the query calculates.")

def check_ambiguity(user_prompt: str, schema_info: str) -> ClarificationResponse:
    sys_prompt = f"""
    You are a Data Analyst. Inspect the user prompt against this PostgreSQL schema:
    {schema_info}
    Determine if key terms like 'new customers', 'sales', or 'active' are ambiguous.
    """
    # Wrapped with call_gemini_with_retry
    response = call_gemini_with_retry(
        client.models.generate_content,
        model="gemini-3.5-flash",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=sys_prompt,
            response_mime_type="application/json",
            response_schema=ClarificationResponse,
            temperature=0.1
        )
    )
    return ClarificationResponse.model_validate_json(response.text)

def generate_sql(user_prompt: str, schema_info: str, selected_context: str = "") -> SQLResponse:
    sys_prompt = f"""
    You are a PostgreSQL expert. Generate valid SQL using ONLY the schema below:
    {schema_info}
    Additional Clarified Context: {selected_context}
    """
    # Wrapped with call_gemini_with_retry
    response = call_gemini_with_retry(
        client.models.generate_content,
        model="gemini-3.5-flash",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=sys_prompt,
            response_mime_type="application/json",
            response_schema=SQLResponse,
            temperature=0.0
        )
    )
    return SQLResponse.model_validate_json(response.text)