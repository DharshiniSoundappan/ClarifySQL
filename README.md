
# 🔍 ClarifySQL Engine
> **High-Precision Text-to-SQL with Interactive Ambiguity Resolution**

[![Live App](https://img.shields.io/badge/Streamlit-Live_Demo-FF4B4B?style=for-the-badge&logo=streamlit)](https://clarifysql-1.streamlit.app)
[![Database](https://img.shields.io/badge/PostgreSQL-Neon_Cloud-00E599?style=for-the-badge&logo=postgresql)](https://neon.tech)
[![AI Engine](https://img.shields.io/badge/LLM-Google_Gemini-4285F4?style=for-the-badge&logo=google-gemini)](https://aistudio.google.com/)

🚀 **Live Application Link:** [https://clarifysql-1.streamlit.app](https://clarifysql-1.streamlit.app)

---

## 📌 Overview

Traditional Text-to-SQL systems often fail in real-world business environments because natural language queries are inherently vague. For instance, a query like *"Show sales for new accounts"* leaves open whether "new" means registered in the last 30 days or made their first transaction this month. When LLMs guess blindly, they return incorrect business metrics without warning.

**ClarifySQL** solves this problem by inserting an **interactive clarification loop** before query generation. It evaluates user prompts against live database schemas, detects ambiguous terms, prompts the user for their explicit intent, and uses structured Pydantic schemas to generate 100% valid PostgreSQL queries.

---

## ✨ Key Features

* 🧠 **Interactive Ambiguity Detection:** Pauses execution to present multi-choice options when vague business terms are detected.
* 📊 **Dynamic Schema Ingestion:** Automatically inspects PostgreSQL metadata and table relations directly from a live cloud database.
* 🛡️ **Structured Output Guarantees:** Utilizes Pydantic schemas with Gemini Structured Outputs to eliminate JSON formatting errors and hallucinations.
* ⚡ **Live Query Execution:** Executes generated queries safely against a cloud PostgreSQL instance via `psycopg2`.
* 🤖 **Natural Language Synthesis:** Summarizes raw SQL result sets into plain-English business takeaways alongside an interactive data table.

---

## 🏗️ Architecture & Workflow


```

[ User Input Query ]
│
▼
[ Dynamic Schema Extractor ] ──► (Reads PostgreSQL Metadata)
│
▼
[ Ambiguity Evaluator ] ───────► (Is prompt ambiguous?)
│                              │
(If Yes)                        (If No)
│                              │
▼                              │
[ User Selects Intent Option ] ──────────┼──► [ Structured SQL Generator ]
│      (Pydantic + Gemini API)
│                 │
│                 ▼
└───► [ Neon PostgreSQL Execution ]
│
▼
[ Business Summary & Table UI ]

```

---

## 🛠️ Tech Stack

* **Frontend Dashboard:** [Streamlit](https://streamlit.io/)
* **AI Model Engine:** [Google Gemini API](https://aistudio.google.com/) (`gemini-3.5-flash`)
* **Schema Validation:** [Pydantic](https://docs.pydantic.dev/)
* **Database:** [Neon Cloud PostgreSQL](https://neon.tech/)
* **Database Connector:** `psycopg2-binary`
* **Language & Environment:** Python 3.10+

---

## 🚀 Local Setup & Installation

### 1. Clone the Repository
```bash
git clone [https://github.com/dharshinisoundappan/ClarifySQL.git](https://github.com/dharshinisoundappan/ClarifySQL.git)
cd ClarifySQL

```

### 2. Set Up Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key_here

DB_HOST=your_neon_host_url
DB_PORT=5432
DB_NAME=neondb
DB_USER=neondb_owner
DB_PASSWORD=your_neon_password

```

### 5. Launch the Streamlit Web Application

```bash
streamlit run app.py

```

---

## 👤 Author

* **Dharshini S**
* **GitHub:** [@dharshinisoundappan](https://www.google.com/search?q=https://github.com/dharshinisoundappan)
* **Live App:** [ClarifySQL Engine](https://www.google.com/url?sa=E&source=gmail&q=https://clarifysql-1.streamlit.app)


