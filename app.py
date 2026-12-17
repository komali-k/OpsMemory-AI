import os
import sqlite3
from pathlib import Path
from datetime import datetime

import streamlit as st
import pandas as pd
from dotenv import load_dotenv
from hindsight_client import Hindsight


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

API_KEY = os.getenv("HINDSIGHT_API_KEY")
BANK_ID = os.getenv("HINDSIGHT_BANK_ID")


st.set_page_config(
    page_title="OpsMemory AI",
    page_icon="🧠",
    layout="wide"
)


# Reuse one Hindsight client across Streamlit reruns
@st.cache_resource
def get_hindsight_client():
    if not API_KEY or not BANK_ID:
        return None

    return Hindsight(
        base_url="https://api.hindsight.ai",
        api_key=API_KEY
    )


# Connect to Hindsight safely
try:
    hindsight = get_hindsight_client()
except Exception as e:
    hindsight = None
    st.error(f"Hindsight connection error: {e}")


# Local SQLite database
conn = sqlite3.connect(
    BASE_DIR / "incidents.db",
    check_same_thread=False
)

conn.execute("""
CREATE TABLE IF NOT EXISTS incidents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    description TEXT,
    resolution TEXT,
    status TEXT
)
""")
conn.commit()


# Dashboard heading
st.title("🧠 OpsMemory AI")
st.caption(
    "A business operations assistant that learns "
    "from past incidents using Hindsight AI."
)

if hindsight:
    st.success("Hindsight memory system connected!")
else:
    st.warning(
        "Hindsight is not connected. "
        "Check your .env settings. Local saving is still available."
    )


# Log a new incident
st.subheader("📝 Log a Business Incident")

with st.form("incident_form"):

    category = st.selectbox(
        "Incident category",
        [
            "Delivery Delay",
            "Customer Complaint",
            "Inventory Issue",
            "Supplier Problem",
            "Other"
        ]
    )

    description = st.text_area(
        "What happened?",
        placeholder="Example: Courier failed to pick up 12 orders today."
    )

    resolution = st.text_area(
        "What action was taken?",
        placeholder="Example: Contacted courier and rescheduled pickup."
    )

    status = st.selectbox(
        "Current status",
        ["Open", "In Progress", "Resolved"]
    )

    submitted = st.form_submit_button("Save Incident")

    if submitted:

        if not description.strip():
            st.warning("Please enter an incident description.")

        else:
            incident_date = datetime.now().strftime(
                "%Y-%m-%d %H:%M"
            )

            # Save to local SQLite database
            conn.execute(
                """
                INSERT INTO incidents
                (date, category, description, resolution, status)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    incident_date,
                    category,
                    description,
                    resolution,
                    status
                )
            )
            conn.commit()

            st.success("Incident saved to local database!")

            # Store the same incident in Hindsight
            if hindsight:
                try:
                    memory_content = (
                        f"Business incident category: {category}. "
                        f"Date: {incident_date}. "
                        f"What happened: {description}. "
                        f"Action taken: {resolution}. "
                        f"Current status: {status}."
                    )

                    hindsight.retain(
                        bank_id=BANK_ID,
                        content=memory_content,
                        context="Small business operational incident"
                    )

                    st.success(
                        "Incident successfully stored in Hindsight memory!"
                    )

                except Exception as e:
                    st.error(
                        "Local saving succeeded, but Hindsight "
                        f"memory storage failed: {e}"
                    )


st.divider()


# Incident history
st.subheader("📋 Incident History")

df = pd.read_sql_query(
    "SELECT * FROM incidents ORDER BY id DESC",
    conn
)

if df.empty:
    st.info("No incidents recorded yet.")

else:
    st.dataframe(df, use_container_width=True)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Incidents", len(df))

    col2.metric(
        "Open Incidents",
        len(df[df["status"] == "Open"])
    )

    col3.metric(
        "Resolved Incidents",
        len(df[df["status"] == "Resolved"])
    )

    st.subheader("📊 Incidents by Category")
    st.bar_chart(df["category"].value_counts())


st.divider()


# Hindsight memory search
st.subheader("🔍 Ask OpsMemory AI")

st.write(
    "Ask a question about previous business incidents. "
    "Hindsight will search its saved memories."
)

question = st.text_input(
    "Enter your question",
    placeholder="Example: Have we faced courier pickup failures before?"
)

if st.button("Search Past Memories"):

    if not question.strip():
        st.warning("Please enter a question.")

    elif not hindsight:
        st.error("Hindsight is not connected.")

    else:
        try:
                with st.spinner("Searching Hindsight memories..."):
                    results = hindsight.recall(
                        bank_id=BANK_ID,
                        query=question
                    )

                st.subheader("🧠 Relevant Past Memories")

                if results.results:
                    for memory in results.results:
                        st.info(memory.text)

                    st.subheader("💡 Suggested Next Steps")

                    memory_text = " ".join(
                        memory.text.lower() for memory in results.results
                    )

                    if "courier" in memory_text and ("pickup" in memory_text or "pick up" in memory_text):
                        st.write("1. Review the courier pickup status.")

                        if "rescheduled" in memory_text or "new pickup" in memory_text:
                            st.write("2. A similar past incident involved contacting courier support and arranging a new pickup.")
                            st.write("3. Consider whether that action is appropriate for the current incident.")
                        elif "inventory" in memory_text or "out of stock" in memory_text:
                             st.write("1. Check the latest inventory records.")
                             if "supplier" in memory_text:
                                  st.write("2. Review the previous supplier communication.")
                                  st.write("3. Check whether replenishment is needed.")    
                    else:
                        st.write("Review the similar past incidents above and choose an appropriate next step.")

                else:
                    st.info("No relevant memories found.")
        except Exception as e:
                    st.error(f"Memory search failed: {e}")


st.divider()

st.caption("Powered by Streamlit, SQLite and Hindsight AI.")
