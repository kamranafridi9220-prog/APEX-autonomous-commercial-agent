
# APEX AI - Lesson 11
# Commercial Risk Intelligence Engine


def calculate_risk(
    contract_value,
    profit_margin,
    industry_match,
    location_match,
    contract_months
):

    risk_score = 0
    risk_factors = []

    # 1. Profitability risk (maximum 30 points)

    if profit_margin < 10:
        risk_score += 30
        risk_factors.append("Very low profit margin")

    elif profit_margin < 20:
        risk_score += 15
        risk_factors.append("Moderate profitability risk")

    # 2. Financial exposure (maximum 25 points)

    if contract_value >= 500000:
        risk_score += 25
        risk_factors.append("High financial exposure")

    elif contract_value >= 100000:
        risk_score += 10
        risk_factors.append("Moderate financial exposure")

    # 3. Contract duration risk (maximum 20 points)

    if contract_months > 36:
        risk_score += 20
        risk_factors.append("Long-term contractual exposure")

    elif contract_months >= 24:
        risk_score += 10
        risk_factors.append("Medium-term contractual exposure")

    # 4. Industry suitability risk (15 points)

    if not industry_match:
        risk_score += 15
        risk_factors.append("Industry mismatch")

    # 5. Location suitability risk (10 points)

    if not location_match:
        risk_score += 10
        risk_factors.append("Location mismatch")

    # Classify overall commercial risk

    if risk_score >= 75:
        risk_level = "CRITICAL"

    elif risk_score >= 50:
        risk_level = "HIGH"

    elif risk_score >= 25:
        risk_level = "MEDIUM"

    else:
        risk_level = "LOW"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "risk_factors": risk_factors
    }


# Test the risk engine

if __name__ == "__main__":

    result = calculate_risk(
        contract_value=150000,
        profit_margin=22,
        industry_match=True,
        location_match=True,
        contract_months=36
    )

    print("APEX AI - COMMERCIAL RISK ENGINE")
    print("=" * 50)

    print(f"Risk Score: {result['risk_score']}/100")
    print(f"Risk Level: {result['risk_level']}")

    print("\nIdentified Risk Factors:")

    for factor in result["risk_factors"]:
        print(f"- {factor}")

    # Test a critical-risk commercial opportunity

    high_risk_result = calculate_risk(
        contract_value=750000,
        profit_margin=7,
        industry_match=False,
        location_match=False,
        contract_months=60
    )

    print("\nCRITICAL RISK OPPORTUNITY TEST")
    print("=" * 50)

    print(f"Risk Score: {high_risk_result['risk_score']}/100")
    print(f"Risk Level: {high_risk_result['risk_level']}")

    print("\nIdentified Risk Factors:")

    for factor in high_risk_result["risk_factors"]:
        print(f"- {factor}")
