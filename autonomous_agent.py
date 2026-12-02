
# ==========================================================
# APEX AI - Autonomous Commercial Agent
# Lesson 12 - Autonomous Tool Execution Loop
# ==========================================================

import os
import json
import math

from openai import OpenAI
from multi_tool_agent import TOOLS, execute_tool


# ==========================================================
# 1. AGENT CONFIGURATION
# ==========================================================

MODEL = "gpt-4.1-mini"

MAX_ITERATIONS = 5

REQUIRED_TOOLS = {
    "calculate_lead_score",
    "calculate_profitability",
    "calculate_risk"
}


# ==========================================================
# 2. VALIDATE COMMERCIAL DATA
# ==========================================================

def validate_company(company):

    required_fields = [
        "name",
        "contract_value",
        "profit_margin",
        "industry_match",
        "location_match",
        "contract_months"
    ]

    for field in required_fields:
        if field not in company:
            raise ValueError(f"Missing field: {field}")

    if not isinstance(company["name"], str):
        raise ValueError("Company name must be text")

    if not company["name"].strip():
        raise ValueError("Company name cannot be empty")

    for field in ["contract_value", "profit_margin"]:
        value = company[field]

        if type(value) not in (int, float):
            raise ValueError(f"{field} must be numeric")

        if not math.isfinite(value):
            raise ValueError(f"{field} must be finite")

    if company["contract_value"] <= 0:
        raise ValueError("Contract value must be positive")

    if not 0 <= company["profit_margin"] <= 100:
        raise ValueError("Invalid profit margin")

    if type(company["contract_months"]) is not int:
        raise ValueError("Contract duration must be an integer")

    if company["contract_months"] <= 0:
        raise ValueError("Invalid contract duration")

    if not isinstance(company["industry_match"], bool):
        raise ValueError("Industry match must be Boolean")

    if not isinstance(company["location_match"], bool):
        raise ValueError("Location match must be Boolean")

    return True


# ==========================================================
# 3. AUTONOMOUS COMMERCIAL AGENT
# ==========================================================

def run_autonomous_agent(company):

    validate_company(company)

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is missing")

    client = OpenAI()

    executed_tools = set()
    commercial_results = {}

    previous_response_id = None

    next_input = json.dumps(company)

    print("=" * 60)
    print("APEX AI - AUTONOMOUS COMMERCIAL AGENT")
    print("=" * 60)

    print(f"Company: {company['name']}")
    print("Commercial data validated successfully.")

    # ======================================================
    # 4. AUTONOMOUS EXECUTION LOOP
    # ======================================================

    for iteration in range(1, MAX_ITERATIONS + 1):

        missing_tools = REQUIRED_TOOLS - executed_tools

        if not missing_tools:
            break

        print(f"\nREASONING CYCLE {iteration}")
        print("=" * 60)

        print(
            "Remaining tools:",
            ", ".join(sorted(missing_tools))
        )

        available_tools = [
            tool for tool in TOOLS
            if tool["name"] in missing_tools
        ]

        request = {
            "model": MODEL,
            "instructions": (
                "You are APEX AI, an autonomous commercial "
                "intelligence agent. "
                "Use the available tools to complete the "
                "commercial assessment. "
                "Request outstanding tools only. "
                "Use the original company data exactly. "
                "Never invent or modify commercial inputs. "
                "Remaining tools: "
                + ", ".join(sorted(missing_tools))
            ),
            "tools": available_tools,
            "tool_choice": "required",
            "input": next_input,
            "max_output_tokens": 1000
        }

        if previous_response_id:
            request["previous_response_id"] = (
                previous_response_id
            )

        response = client.responses.create(**request)

        tool_outputs = []

        for item in response.output:

            if item.type != "function_call":
                continue

            tool_name = item.name

            arguments = json.loads(item.arguments)

            print(f"\nRequested tool: {tool_name}")

            if tool_name not in missing_tools:
                raise ValueError(
                    f"Unexpected tool: {tool_name}"
                )

            # Validate exact argument names

            schema = next(
                tool for tool in available_tools
                if tool["name"] == tool_name
            )

            expected_keys = set(
                schema["parameters"]["required"]
            )

            if set(arguments) != expected_keys:
                raise ValueError(
                    f"Invalid arguments for {tool_name}"
                )

            # Validate argument types and values

            for key, value in arguments.items():

                expected = company[key]

                if isinstance(expected, bool):
                    if type(value) is not bool:
                        raise ValueError(
                            f"Invalid Boolean: {key}"
                        )

                elif type(expected) is int:
                    if key == "contract_months":
                        if type(value) is not int:
                            raise ValueError(
                                f"Invalid integer: {key}"
                            )
                    elif type(value) not in (int, float):
                        raise ValueError(
                            f"Invalid number: {key}"
                        )

                elif type(expected) is float:
                    if type(value) not in (int, float):
                        raise ValueError(
                            f"Invalid number: {key}"
                        )

                if value != expected:
                    raise ValueError(
                        f"Modified commercial input: {key}"
                    )

            result = execute_tool(
                tool_name,
                arguments,
                company
            )

            executed_tools.add(tool_name)

            commercial_results[tool_name] = result

            print(f"Executed successfully: {tool_name}")

            print(json.dumps(result, indent=4))

            tool_outputs.append({
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": json.dumps(result)
            })

        if not tool_outputs:
            raise RuntimeError(
                "No executable tools were requested"
            )

        previous_response_id = response.id

        next_input = tool_outputs

        print(
            f"\nCompleted tools: "
            f"{len(executed_tools)}/"
            f"{len(REQUIRED_TOOLS)}"
        )

    # ======================================================
    # 5. VERIFY COMPLETION
    # ======================================================

    missing_tools = REQUIRED_TOOLS - executed_tools

    if missing_tools:
        raise RuntimeError(
            "Execution limit reached. Missing tools: "
            + ", ".join(sorted(missing_tools))
        )

    print("\nAll commercial tools completed successfully.")

    # ======================================================
    # 6. COMMERCIAL INTELLIGENCE SUMMARY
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

    print(f"Risk Score: {risk['risk_score']}/100")
    print(f"Risk Level: {risk['risk_level']}")

    # ======================================================
    # 7. FINAL STRATEGIC RECOMMENDATION
    # ======================================================

    print("\nGenerating autonomous commercial report...")

    final_response = client.responses.create(
        model=MODEL,
        previous_response_id=previous_response_id,
        input=next_input,
        tools=TOOLS,
        tool_choice="none",
        max_output_tokens=2000,
        instructions=(
            "You are APEX AI, a senior commercial strategist. "
            "Generate a professional report using all "
            "commercial tool results. "

            "Include: "
            "1. Executive Summary. "
            "2. Lead Qualification. "
            "3. Financial Intelligence. "
            "4. Commercial Risk Assessment. "
            "5. Risk Mitigation Strategy. "
            "6. Competitive Sales Strategy. "
            "7. Pursue, Review or Reject Decision. "
            "8. Three Practical Next Actions. "

            "Distinguish supplied facts from assumptions. "
            "Do not invent financial or customer information. "
            "Explain that all calculations depend on "
            "supplied inputs and prototype business rules. "
            "Treat this opportunity as fictional and "
            "unverified. Require appropriate due diligence "
            "before any binding commercial commitment."
        )
    )

    print("\nAPEX AI - AUTONOMOUS STRATEGIC REPORT")
    print("=" * 60)

    print(final_response.output_text)

    return {
        "company": company,
        "completed_tools": sorted(executed_tools),
        "commercial_results": commercial_results,
        "strategic_report": final_response.output_text,
        "reasoning_cycles": iteration
    }


# ==========================================================
# 8. TEST COMMERCIAL OPPORTUNITY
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

    run_autonomous_agent(company)
