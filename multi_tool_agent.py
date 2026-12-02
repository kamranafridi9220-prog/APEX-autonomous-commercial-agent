
# APEX AI - Multi-Tool Commercial Agent
# Lesson 10

import os
import json

from openai import OpenAI
from lead_scoring import calculate_lead_score
from profitability_engine import calculate_profitability


TOOLS = [
    {
        "type": "function",
        "name": "calculate_lead_score",
        "description": "Calculate a commercial lead score.",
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
        "description": "Calculate estimated contract profitability.",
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
    }
]


print("APEX AI - MULTI-TOOL AGENT")
print("=" * 50)

print(f"Available tools: {len(TOOLS)}")

for tool in TOOLS:
    print(f"Tool registered: {tool['name']}")

# Connect to OpenAI

client = OpenAI()

# Sample commercial opportunity

company = {
    "name": "London Commercial Properties Ltd",
    "contract_value": 150000,
    "profit_margin": 22,
    "industry_match": True,
    "location_match": True,
    "contract_months": 36
}

print("\nSending commercial opportunity to APEX AI...")

response = client.responses.create(
    model="gpt-4.1-mini",
    instructions=(
        "You are APEX, a commercial intelligence agent. "
        "Request both available tools to evaluate "
        "the supplied business opportunity. "
        "Do not invent or modify the supplied data."
    ),
    tools=TOOLS,
    tool_choice="required",
    input=json.dumps(company)
)

print("\nAI REQUESTED TOOLS")
print("=" * 50)

for item in response.output:
    if item.type == "function_call":
        print(f"\nRequested tool: {item.name}")
        print(f"Arguments: {item.arguments}")

# Execute AI-requested tools

tool_outputs = []

print("\nEXECUTING COMMERCIAL TOOLS")
print("=" * 50)

for item in response.output:

    if item.type != "function_call":
        continue

    arguments = json.loads(item.arguments)

    if item.name == "calculate_lead_score":

        score, priority = calculate_lead_score(
            **arguments
        )

        result = {
            "score": score,
            "priority": priority
        }

    elif item.name == "calculate_profitability":

        result = calculate_profitability(
            **arguments
        )

    else:
        raise ValueError(f"Unknown tool: {item.name}")

    print(f"\nExecuted: {item.name}")
    print(json.dumps(result, indent=4))

    tool_outputs.append({
        "type": "function_call_output",
        "call_id": item.call_id,
        "output": json.dumps(result)
    })

print("\nTool execution completed.")

# Generate final commercial intelligence report

executed_tools = {
    item.name
    for item in response.output
    if item.type == "function_call"
}

required_tools = {
    "calculate_lead_score",
    "calculate_profitability"
}

if not required_tools.issubset(executed_tools):
    raise RuntimeError("Both commercial tools must execute.")

print("\nGenerating final commercial assessment...")

final_response = client.responses.create(
    model="gpt-4.1-mini",
    previous_response_id=response.id,
    input=tool_outputs,
    tools=TOOLS,
    tool_choice="none",
    instructions=(
        "You are APEX AI, a senior commercial analyst. "
        "Generate a professional commercial intelligence report "
        "using the actual tool results. "
        "Include the following sections: "
        "1. Executive Summary. "
        "2. Lead Qualification. "
        "3. Financial Analysis. "
        "4. Commercial Risks. "
        "5. Recommended Sales Strategy. "
        "6. Three Next Actions. "
        "Distinguish supplied facts from assumptions. "
        "Do not invent financial figures or customer facts. "
        "Treat the opportunity as fictional and unverified."
    )
)

print("\nAPEX AI - FINAL COMMERCIAL ASSESSMENT")
print("=" * 60)
print(final_response.output_text)
