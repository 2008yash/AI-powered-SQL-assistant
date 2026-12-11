
import streamlit as st
import os
import sqlite3
from dotenv import load_dotenv
from openai import (
    OpenAI,
    RateLimitError,
    AuthenticationError,
    APIConnectionError,
    APIStatusError
)

# ==========================================
# ENVIRONMENT CONFIGURATION
# ==========================================

load_dotenv()

st.set_page_config(
    page_title="AI SQL Assistant",
    page_icon="🧠",
    layout="centered"
)

# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DB_NAME = "student.db"


def init_db():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS STUDENT (
            NAME TEXT,
            CLASS TEXT,
            SECTION TEXT,
            MARKS INTEGER
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM STUDENT")

    if cursor.fetchone()[0] == 0:

        data = [
            ('Ashutosh', 'Gen AI', 'A', 90),
            ('Anupam', 'DGen AI', 'B', 100),
            ('Evanjilin', 'Power BI', 'A', 86),
            ('Nidhi', 'Web DevOps', 'A', 50),
            ('Parshvi', 'Power BI', 'A', 35)
        ]

        cursor.executemany(
            "INSERT INTO STUDENT VALUES (?, ?, ?, ?)",
            data
        )

    conn.commit()
    conn.close()


# ==========================================
# SQL EXECUTION
# ==========================================

def execute_sql_query(sql):

    sql = sql.strip()

    # Allow only SELECT or WITH queries
    if not (
        sql.lower().startswith("select")
        or sql.lower().startswith("with")
    ):
        raise ValueError(
            "Only SELECT queries are allowed."
        )

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    try:

        # Prevent database modifications
        conn.execute("PRAGMA query_only = ON")

        cursor.execute(sql)

        if cursor.description is None:
            raise ValueError(
                "The generated query did not return data."
            )

        columns = [
            description[0]
            for description in cursor.description
        ]

        rows = cursor.fetchall()

        conn.close()

        return columns, rows

    except Exception:
        conn.close()
        raise


# ==========================================
# OPENAI CONFIGURATION
# ==========================================

def get_api_key():

    # Streamlit Cloud secrets first
    try:
        key = st.secrets["OPENAI_API_KEY"]

        if key:
            return key

    except Exception:
        pass

    # Local .env fallback
    return os.getenv("OPENAI_API_KEY")


api_key = get_api_key()

if not api_key:

    st.error(
        "OPENAI_API_KEY not found. "
        "Configure your .env or Streamlit Secrets."
    )

    st.stop()


client = OpenAI(api_key=api_key)


# ==========================================
# AI SQL GENERATOR
# ==========================================

def get_openai_response(question):

    prompt = f"""
You are an expert SQLite SQL developer.

Your task is to convert natural language
questions into valid SQLite SELECT queries.

DATABASE TABLE:

STUDENT(
    NAME TEXT,
    CLASS TEXT,
    SECTION TEXT,
    MARKS INTEGER
)

STRICT RULES:

1. Generate only valid SQLite SQL.
2. Output only one SQL query.
3. Do not provide explanations.
4. Do not use markdown.
5. Only generate SELECT or WITH queries.
6. Never generate INSERT, UPDATE, DELETE or DROP.
7. Use only the STUDENT table and its columns.
8. Do not invent columns.

USER QUESTION:

{question}
"""

    try:

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )

        sql = response.output_text.strip()

        # Remove accidental SQL markdown
        if sql.startswith("```"):
            sql = sql.replace("```sql", "")
            sql = sql.replace("```", "").strip()

        return sql

    except RateLimitError as e:

        error_code = getattr(e, "code", None)

        if error_code == "insufficient_quota":

            st.error(
                "Your OpenAI API quota is exhausted. "
                "Check your API billing and usage limits."
            )

        else:

            st.error(
                "OpenAI request rate limit reached. "
                "Please wait and try again."
            )

        return None

    except AuthenticationError:

        st.error(
            "Invalid API key. "
            "Check your OpenAI API key configuration."
        )

        return None

    except APIConnectionError:

        st.error(
            "Unable to connect to OpenAI. "
            "Check your internet connection."
        )

        return None

    except APIStatusError as e:

        st.error(
            f"OpenAI API returned an error: {e.status_code}"
        )

        return None

    except Exception as e:

        st.error(
            f"Unexpected error: {type(e).__name__}: {e}"
        )

        return None


# ==========================================
# INITIALIZE DATABASE
# ==========================================

init_db()


# ==========================================
# STREAMLIT USER INTERFACE
# ==========================================

st.title("🧠 AI-Powered SQL Generator")

st.subheader(
    "C.U. Shah Polytechnic – Surendranagar"
)

st.write(
    "Ask questions about your student database "
    "in simple English."
)

st.divider()

question = st.text_input(
    "Ask your database question:",
    placeholder="Example: Show students who scored more than 80 marks"
)

submit = st.button(
    "🚀 Generate & Run SQL",
    use_container_width=True
)


# ==========================================
# PROCESS USER QUESTION
# ==========================================

if submit:

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        with st.spinner(
            "AI is generating your SQL query..."
        ):

            sql_query = get_openai_response(question)

        if sql_query:

            st.subheader("Generated SQL Query")

            st.code(
                sql_query,
                language="sql"
            )

            try:

                results = execute_sql_query(sql_query)

                columns, rows = results

                st.subheader("Query Results")

                if rows:

                    display_data = [
                        dict(zip(columns, row))
                        for row in rows
                    ]

                    st.dataframe(
                        display_data,
                        use_container_width=True
                    )

                    st.success(
                        f"{len(rows)} record(s) found."
                    )

                else:

                    st.info("No records found.")

            except Exception as e:

                st.error(
                    f"SQL Execution Error: {e}"
                )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AI SQL Assistant | Python | Streamlit | SQLite | OpenAI"
)


