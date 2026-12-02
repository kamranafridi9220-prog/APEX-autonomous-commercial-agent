
# ==========================================================
# APEX AI - Autonomous Commercial Agent
# Lesson 13 - Persistent Commercial Memory Engine
# ==========================================================

import sqlite3
import json

from pathlib import Path
from datetime import datetime, timezone
from contextlib import closing


# ==========================================================
# 1. DATABASE CONFIGURATION
# ==========================================================

DATABASE_NAME = Path(__file__).resolve().parent / "apex_memory.db"


# ==========================================================
# 2. INITIALISE DATABASE
# ==========================================================

def initialise_database():

    with closing(sqlite3.connect(DATABASE_NAME)) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS commercial_assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_name TEXT NOT NULL,
                contract_value REAL NOT NULL,
                profit_margin REAL NOT NULL,
                contract_months INTEGER NOT NULL,
                lead_score INTEGER NOT NULL,
                lead_priority TEXT NOT NULL,
                estimated_profit REAL NOT NULL,
                risk_score INTEGER NOT NULL,
                risk_level TEXT NOT NULL,
                company_data TEXT NOT NULL,
                commercial_results TEXT NOT NULL,
                strategic_report TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()

    print("APEX memory database initialised successfully.")


# ==========================================================
# 3. SAVE COMMERCIAL ASSESSMENT
# ==========================================================

def save_assessment(agent_result):

    company = agent_result["company"]
    results = agent_result["commercial_results"]

    lead = results["calculate_lead_score"]
    finance = results["calculate_profitability"]
    risk = results["calculate_risk"]

    created_at = datetime.now(timezone.utc).isoformat()

    with closing(sqlite3.connect(DATABASE_NAME)) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO commercial_assessments (
                company_name,
                contract_value,
                profit_margin,
                contract_months,
                lead_score,
                lead_priority,
                estimated_profit,
                risk_score,
                risk_level,
                company_data,
                commercial_results,
                strategic_report,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            company["name"],
            company["contract_value"],
            company["profit_margin"],
            company["contract_months"],
            lead["score"],
            lead["priority"],
            finance["estimated_profit"],
            risk["risk_score"],
            risk["risk_level"],
            json.dumps(company),
            json.dumps(results),
            agent_result["strategic_report"],
            created_at
        ))

        assessment_id = cursor.lastrowid

        connection.commit()

    print(
        f"Commercial assessment saved successfully. "
        f"Record ID: {assessment_id}"
    )

    return assessment_id


# ==========================================================
# 4. RETRIEVE ALL COMMERCIAL ASSESSMENTS
# ==========================================================

def retrieve_assessments():

    with closing(sqlite3.connect(DATABASE_NAME)) as connection:

        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM commercial_assessments
            ORDER BY id DESC
        """)

        records = cursor.fetchall()

    return [dict(record) for record in records]


# ==========================================================
# 5. SEARCH COMPANY HISTORY
# ==========================================================

def search_company(company_name):

    with closing(sqlite3.connect(DATABASE_NAME)) as connection:

        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM commercial_assessments
            WHERE company_name LIKE ?
            ORDER BY id DESC
        """, (f"%{company_name}%",))

        records = cursor.fetchall()

    return [dict(record) for record in records]


# ==========================================================
# 6. DISPLAY COMMERCIAL MEMORY
# ==========================================================

def display_memory():

    records = retrieve_assessments()

    print("\nAPEX AI - COMMERCIAL MEMORY")
    print("=" * 60)

    print(f"Total stored assessments: {len(records)}")

    if not records:

        print("No commercial assessments stored yet.")
        return

    for record in records:

        print("\n" + "-" * 60)

        print(f"Record ID: {record['id']}")
        print(f"Company: {record['company_name']}")

        print(
            f"Contract Value: "
            f"£{record['contract_value']:,.2f}"
        )

        print(
            f"Estimated Profit: "
            f"£{record['estimated_profit']:,.2f}"
        )

        print(f"Lead Score: {record['lead_score']}/100")
        print(f"Lead Priority: {record['lead_priority']}")

        print(f"Risk Score: {record['risk_score']}/100")
        print(f"Risk Level: {record['risk_level']}")

        print(f"Assessment Date: {record['created_at']}")


# ==========================================================
# 7. TEST MEMORY ENGINE
# ==========================================================

if __name__ == "__main__":

    print("=" * 60)
    print("APEX AI - PERSISTENT MEMORY ENGINE")
    print("=" * 60)

    initialise_database()

    display_memory()
