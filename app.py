import streamlit as st
import pandas as pd
from schema_extractor import extract_schema
from engine import check_ambiguity, generate_sql
from executor import execute_query, synthesize_answer

# Page Configuration
st.set_page_config(
    page_title="ClarifySQL Engine",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 ClarifySQL Engine")
st.subheader("High-Precision Text-to-SQL with Interactive Ambiguity Resolution")

# Initialize Session State Variables
if "schema_info" not in st.session_state:
    st.session_state.schema_info = extract_schema()

if "ambiguity_res" not in st.session_state:
    st.session_state.ambiguity_res = None

if "user_prompt" not in st.session_state:
    st.session_state.user_prompt = ""

# Sidebar: Schema Viewer
with st.sidebar:
    st.header(" PostgreSQL Schema")
    st.text(st.session_state.schema_info)

# Main Input Section
user_input = st.text_input(
    "Ask a question about your database:", 
    placeholder="e.g., Show sales for new accounts",
    key="input_box"
)

# Handle New Search Submission
if st.button("Submit Query", type="primary") and user_input:
    st.session_state.user_prompt = user_input
    with st.spinner("Analyzing query clarity against database schema..."):
        st.session_state.ambiguity_res = check_ambiguity(user_input, st.session_state.schema_info)

# Function to run the SQL pipeline
def process_sql_execution(selected_context=""):
    st.markdown("---")
    
    # 1. Generate Structured SQL
    with st.spinner("Generating validated SQL query..."):
        sql_res = generate_sql(
            st.session_state.user_prompt, 
            st.session_state.schema_info, 
            selected_context
        )
    
    st.success("SQL Query Successfully Generated!")
    
    # Display Query Code Box
    st.markdown("### Generated PostgreSQL Query")
    st.code(sql_res.sql_query, language="sql")
    st.caption(f"**AI Reasoning:** {sql_res.explanation}")

    # 2. Execute Query on Neon Database
    with st.spinner("Executing on Neon Cloud Database..."):
        cols, rows = execute_query(sql_res.sql_query)
    
    # 3. Display Data Table & Synthesized Result
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### 📊 Query Execution Output")
        if rows:
            df = pd.DataFrame(rows, columns=cols)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("Query executed successfully, but returned 0 rows.")

    with col2:
        st.markdown("### 🤖 Business Intelligence Summary")
        with st.spinner("Synthesizing plain English answer..."):
            summary = synthesize_answer(st.session_state.user_prompt, cols, rows)
            st.info(summary)

# Interactive Clarification Workflow
if st.session_state.ambiguity_res:
    res = st.session_state.ambiguity_res
    
    if res.is_ambiguous:
        st.warning("⚠️ **Ambiguous Query Detected!** Your question has multiple interpretations.")
        st.write("Please select your intended meaning to continue:")
        
        # Render dynamic selection buttons for each option
        for idx, option in enumerate(res.clarification_options):
            if st.button(f"👉 {option}", key=f"opt_{idx}"):
                process_sql_execution(selected_context=option)
    else:
        st.success(" Query is clear and unambiguous!")
        process_sql_execution(selected_context="")