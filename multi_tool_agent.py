
# ==========================================================
# APEX AI - Autonomous Commercial Agent
# Lesson 11 - Multi-Tool Commercial Intelligence
# ==========================================================

import os
import json

from openai import OpenAI
from lead_scoring import calculate_lead_score
from profitability_engine import calculate_profitability
from risk_engine import calculate_risk


# ==========================================================
# 1. DEFINE AI TOOLS
# ==========================================================

TOOLS = [
    {
        "type": "function",
        "name": "calculate_lead_score",
        "description": (
            "Calculate commercial opportunity score "
            "and lead priority."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "contract_value": {"type": "number"},
                "profit_margin": {"type": "number"},
                "industry_match": {"type": "boolean"},
                "location_match": {"type": "boolean"},
                "contract_months": {"type": "integer"}
            },
            "required": [
                "contract_value",
                "profit_margin",
                "industry_match",
                "location_match",
                "contract_months"
            ],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "calculate_profitability",
        "description": (
            "Calculate estimated contract costs, profit, "
            "monthly revenue and monthly profit."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "contract_value": {"type": "number"},
                "profit_margin": {"type": "number"},
                "contract_months": {"type": "integer"}
            },
            "required": [
                "contract_value",
                "profit_margin",
                "contract_months"
            ],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "calculate_risk",
        "description": (
            "Calculate commercial risk score, risk level "
            "and identified risk factors."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "contract_value": {"type": "number"},
                "profit_margin": {"type": "number"},
                "industry_match": {"type": "boolean"},
                "location_match": {"type": "boolean"},
                "contract_months": {"type": "integer"}
            },
            "required": [
                "contract_value",
                "profit_margin",
                "industry_match",
                "location_match",
                "contract_months"
            ],
            "additionalProperties": False
        },
        "strict": True
    }
]


# ==========================================================
# 2. EXECUTE COMMERCIAL TOOLS
# ==========================================================

def execute_tool(tool_name, arguments, company):

    # Ensure the AI has not modified supplied data

    for key, value in arguments.items():
        if key not in company or company[key] != value:
            raise ValueError(
                f"Invalid or modified input: {key}"
            )

    if tool_name == "calculate_lead_score":

        score, priority = calculate_lead_score(
            **arguments
        )

        return {
            "score": score,
            "priority": priority
        }

    elif tool_name == "calculate_profitability":

        return calculate_profitability(
            **arguments
        )

    elif tool_name == "calculate_risk":

        return calculate_risk(
            **arguments
        )

    else:
        raise ValueError(f"Unknown tool: {tool_name}")


# ==========================================================
# 3. MAIN AI AGENT
# ==========================================================

def run_agent(company):

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is missing")

    client = OpenAI()

    print("=" * 60)
    print("APEX AI - AUTONOMOUS COMMERCIAL AGENT")
    print("=" * 60)

    print(f"\nCompany: {company['name']}")
    print(f"Available tools: {len(TOOLS)}")

    for tool in TOOLS:
        print(f"Tool registered: {tool['name']}")

    print("\nSending opportunity to APEX AI...")

    # Request commercial tools from OpenAI

    response = client.responses.create(
        model="gpt-4.1-mini",
        instructions=(
            "You are APEX AI, a senior commercial "
            "intelligence agent specialising in B2B sales "
            "and business development. "
            "Request all three available tools: "
            "calculate_lead_score, "
            "calculate_profitability, "
            "and calculate_risk. "
            "Use only the supplied company data. "
            "Do not invent or modify any inputs."
        ),
        tools=TOOLS,
        tool_choice="required",
        input=json.dumps(company)
    )

    # Execute requested tools

    tool_outputs = []
    executed_tools = set()
    commercial_results = {}

    print("\nEXECUTING COMMERCIAL INTELLIGENCE TOOLS")
    print("=" * 60)

    for item in response.output:

        if item.type != "function_call":
            continue

        arguments = json.loads(item.arguments)

        print(f"\nRequested tool: {item.name}")

        result = execute_tool(
            item.name,
            arguments,
            company
        )

        executed_tools.add(item.name)
        commercial_results[item.name] = result

        print(f"Executed: {item.name}")
        print(json.dumps(result, indent=4))

        tool_outputs.append({
            "type": "function_call_output",
            "call_id": item.call_id,
            "output": json.dumps(result)
        })

    # Confirm all required tools executed

    required_tools = {
        "calculate_lead_score",
        "calculate_profitability",
        "calculate_risk"
    }

    missing_tools = required_tools - executed_tools

    if missing_tools:
        raise RuntimeError(
            f"Missing commercial tools: {sorted(missing_tools)}"
        )

    print("\nAll three commercial tools executed successfully.")

    # ======================================================
    # 4. COMMERCIAL INTELLIGENCE SUMMARY
    # ======================================================

    lead = commercial_results["calculate_lead_score"]
    finance = commercial_results["calculate_profitability"]
    risk = commercial_results["calculate_risk"]

    print("\nCOMMERCIAL INTELLIGENCE SUMMARY")
    print("=" * 60)

    print(f"Company: {company['name']}")
    print(f"Lead Score: {lead['score']}/100")
    print(f"Lead Priority: {lead['priority']}")

    print(
        f"Contract Value: "
        f"£{finance['contract_value']:,.2f}"
    )

    print(
        f"Estimated Cost: "
        f"£{finance['estimated_cost']:,.2f}"
    )

    print(
        f"Estimated Profit: "
        f"£{finance['estimated_profit']:,.2f}"
    )

    print(f"Profit Margin: {finance['profit_margin']}%")

    print(
        f"Monthly Revenue: "
        f"£{finance['monthly_revenue']:,.2f}"
    )

    print(
        f"Monthly Profit: "
        f"£{finance['monthly_profit']:,.2f}"
    )

    print(f"Risk Score: {risk['risk_score']}/100")
    print(f"Risk Level: {risk['risk_level']}")

    print("\nIdentified Risk Factors:")

    for factor in risk["risk_factors"]:
        print(f"- {factor}")

    # ======================================================
    # 5. GENERATE STRATEGIC AI REPORT
    # ======================================================

    print("\nGenerating strategic commercial assessment...")

    final_response = client.responses.create(
        model="gpt-4.1-mini",
        previous_response_id=response.id,
        input=tool_outputs,
        tools=TOOLS,
        tool_choice="none",
        instructions=(
            "You are APEX AI, a senior commercial strategist. "
            "Generate a professional commercial intelligence "
            "report using the actual tool results. "

            "Include these sections: "

            "1. Executive Summary. "
            "2. Commercial Opportunity Assessment. "
            "3. Lead Qualification and Priority. "
            "4. Financial and Profitability Analysis. "
            "5. Commercial Risk Assessment. "
            "6. Recommended Risk Mitigation. "
            "7. Strategic Sales Recommendation. "
            "8. Pursue, Review or Reject Recommendation. "
            "9. Three Practical Next Actions. "

            "Do not invent financial figures or customer facts. "
            "Distinguish supplied facts from assumptions. "
            "Explain that risk scores are based on prototype "
            "business rules and are not independently validated. "
            "Do not recommend a binding commercial commitment "
            "without appropriate due diligence. "
            "Treat the opportunity as fictional and unverified."
        )
    )

    print("\nAPEX AI - STRATEGIC COMMERCIAL REPORT")
    print("=" * 60)

    print(final_response.output_text)

    return {
        "company": company,
        "commercial_results": commercial_results,
        "strategic_report": final_response.output_text
    }


# ==========================================================
# 6. SAMPLE COMMERCIAL OPPORTUNITY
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

    run_agent(company)
