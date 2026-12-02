
# APEX AI - Lesson 10
# Commercial Profitability Engine


def calculate_profitability(
    contract_value,
    profit_margin,
    contract_months
):
    if contract_value <= 0:
        raise ValueError("Contract value must be positive")

    if not 0 <= profit_margin <= 100:
        raise ValueError("Profit margin must be between 0 and 100")

    if contract_months <= 0:
        raise ValueError("Contract duration must be positive")

    estimated_profit = contract_value * (profit_margin / 100)
    estimated_cost = contract_value - estimated_profit

    monthly_revenue = contract_value / contract_months
    monthly_profit = estimated_profit / contract_months

    return {
        "contract_value": round(contract_value, 2),
        "estimated_cost": round(estimated_cost, 2),
        "estimated_profit": round(estimated_profit, 2),
        "profit_margin": profit_margin,
        "contract_months": contract_months,
        "monthly_revenue": round(monthly_revenue, 2),
        "monthly_profit": round(monthly_profit, 2)
    }


if __name__ == "__main__":

    result = calculate_profitability(
        contract_value=150000,
        profit_margin=22,
        contract_months=36
    )

    print("APEX AI - PROFITABILITY ENGINE")
    print("=" * 45)

    for key, value in result.items():
        print(f"{key}: {value}")
