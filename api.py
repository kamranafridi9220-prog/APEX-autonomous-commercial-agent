
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from lead_scoring import calculate_lead_score
from profitability_engine import calculate_profitability
from risk_engine import calculate_risk

from memory_engine import (
    initialise_database,
    retrieve_assessments
)

from market_intelligence import discover_opportunities


app = FastAPI(
    title="APEX AI",
    description="Autonomous Commercial Intelligence API",
    version="1.0.0"
)


class Opportunity(BaseModel):

    name: str = Field(min_length=1, max_length=200)

    contract_value: float = Field(
        gt=0,
        allow_inf_nan=False
    )

    profit_margin: float = Field(ge=0, le=100)

    contract_months: int = Field(gt=0)

    industry_match: bool = True

    location_match: bool = True


@app.get("/")
def home():

    return {
        "system": "APEX AI",
        "version": "1.0.0",
        "status": "operational"
    }


@app.get("/health")
def health():

    return {"status": "healthy"}


@app.post("/assess")
def assess(company: Opportunity):

    score, priority = calculate_lead_score(
        company.contract_value,
        company.profit_margin,
        company.industry_match,
        company.location_match,
        company.contract_months
    )

    finance = calculate_profitability(
        company.contract_value,
        company.profit_margin,
        company.contract_months
    )

    risk = calculate_risk(
        company.contract_value,
        company.profit_margin,
        company.industry_match,
        company.location_match,
        company.contract_months
    )

    return {
        "company": company.name,
        "lead_score": score,
        "lead_priority": priority,
        "financial_intelligence": finance,
        "risk_assessment": risk,
        "disclaimer": (
            "Prototype commercial decision support. "
            "Independent due diligence required."
        )
    }


@app.get("/memory")
def memory():

    initialise_database()

    records = retrieve_assessments()

    return {
        "total_assessments": len(records),
        "assessments": records
    }


@app.get("/tenders")
def tenders():

    try:

        opportunities = discover_opportunities(
            days=30,
            max_pages=10
        )

        return {
            "total_opportunities": len(opportunities),
            "opportunities": opportunities
        }

    except Exception:

        raise HTTPException(
            status_code=502,
            detail="Procurement data retrieval failed"
        )
