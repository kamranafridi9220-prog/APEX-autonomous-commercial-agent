
# ==========================================================
# APEX AI - Autonomous Commercial Agent
# Lesson 13 - Persistent Autonomous Intelligence
# ==========================================================

from autonomous_agent import run_autonomous_agent

from memory_engine import (
    initialise_database,
    save_assessment,
    retrieve_assessments,
    search_company,
    display_memory
)


# ==========================================================
# 1. PERSISTENT AUTONOMOUS AGENT
# ==========================================================

def run_persistent_agent(company):

    print("=" * 60)
    print("APEX AI - PERSISTENT AUTONOMOUS AGENT")
    print("=" * 60)

    # Initialise commercial memory

    initialise_database()

    # Retrieve previous company assessments

    previous_assessments = search_company(
        company["name"]
    )

    print("\nHISTORICAL COMMERCIAL INTELLIGENCE")
    print("=" * 60)

    print(
        f"Previous assessments found: "
        f"{len(previous_assessments)}"
    )

    if previous_assessments:

        latest = previous_assessments[0]

        print("\nLatest historical assessment:")

        print(f"Company: {latest['company_name']}")
        print(f"Lead Score: {latest['lead_score']}/100")
        print(f"Risk Score: {latest['risk_score']}/100")

        print(
            f"Estimated Profit: "
            f"£{latest['estimated_profit']:,.2f}"
        )

        print(f"Assessment Date: {latest['created_at']}")

    else:

        print("No previous company intelligence found.")

    # ======================================================
    # 2. RUN AUTONOMOUS COMMERCIAL ASSESSMENT
    # ======================================================

    print("\nStarting autonomous commercial analysis...")

    agent_result = run_autonomous_agent(company)

    if not agent_result["strategic_report"].strip():
        raise RuntimeError("Strategic report is empty")

    # ======================================================
    # 3. SAVE RESULTS TO PERSISTENT MEMORY
    # ======================================================

    print("\nSAVING COMMERCIAL INTELLIGENCE")
    print("=" * 60)

    assessment_id = save_assessment(agent_result)

    # ======================================================
    # 4. COMPARE HISTORICAL PERFORMANCE
    # ======================================================

    if previous_assessments:

        previous = previous_assessments[0]

        results = agent_result["commercial_results"]

        current_lead = results["calculate_lead_score"]
        current_finance = results["calculate_profitability"]
        current_risk = results["calculate_risk"]

        lead_change = (
            current_lead["score"]
            - previous["lead_score"]
        )

        profit_change = (
            current_finance["estimated_profit"]
            - previous["estimated_profit"]
        )

        risk_change = (
            current_risk["risk_score"]
            - previous["risk_score"]
        )

        print("\nHISTORICAL PERFORMANCE COMPARISON")
        print("=" * 60)

        print(
            f"Lead Score Change: "
            f"{lead_change:+d} points"
        )

        print(
            f"Estimated Profit Change: "
            f"£{profit_change:+,.2f}"
        )

        print(
            f"Risk Score Change: "
            f"{risk_change:+d} points"
        )

    # ======================================================
    # 5. DISPLAY PERSISTENT MEMORY
    # ======================================================

    display_memory()

    print("\nPERSISTENT AGENT EXECUTION COMPLETE")
    print("=" * 60)

    print(f"Saved Assessment ID: {assessment_id}")

    print(
        f"Total Stored Assessments: "
        f"{len(retrieve_assessments())}"
    )

    return {
        "assessment_id": assessment_id,
        "agent_result": agent_result,
        "previous_assessments": previous_assessments
    }


# ==========================================================
# 6. TEST COMMERCIAL OPPORTUNITY
# ==========================================================

if __name__ == "__main__":

    company = {
        "name": "London Commercial Properties Ltd",
        "contract_value": 150000,
        "profit_margin": 22,
        "industry_match": True,
        "location_match": True,
        "contract_months": 36
    }

    run_persistent_agent(company)
