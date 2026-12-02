
import pytest

from fastapi.testclient import TestClient
from api import app
from lead_scoring import calculate_lead_score
from profitability_engine import calculate_profitability
from risk_engine import calculate_risk

client = TestClient(app)


def test_lead_scoring():

    score, priority = calculate_lead_score(
        150000, 22, True, True, 36
    )

    assert score == 100
    assert priority == "HIGH"


def test_profitability():

    result = calculate_profitability(
        150000, 22, 36
    )

    assert result["estimated_profit"] == 33000
    assert result["estimated_cost"] == 117000


def test_low_risk():

    result = calculate_risk(
        150000, 22, True, True, 36
    )

    assert result["risk_score"] == 20
    assert result["risk_level"] == "LOW"


def test_critical_risk():

    result = calculate_risk(
        750000, 7, False, False, 60
    )

    assert result["risk_score"] == 100
    assert result["risk_level"] == "CRITICAL"


def test_invalid_contract():

    with pytest.raises(ValueError):
        calculate_profitability(-1000, 22, 36)


def test_api_home():

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["system"] == "APEX AI"


def test_api_health():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_api_assessment():

    response = client.post(
        "/assess",
        json={
            "name": "Test Company",
            "contract_value": 150000,
            "profit_margin": 22,
            "contract_months": 36,
            "industry_match": True,
            "location_match": True
        }
    )

    assert response.status_code == 200

    result = response.json()

    assert result["lead_score"] == 100

    assert (
        result["financial_intelligence"]["estimated_profit"]
        == 33000
    )


def test_api_invalid_assessment():

    response = client.post(
        "/assess",
        json={
            "name": "Test Company",
            "contract_value": -1000,
            "profit_margin": 22,
            "contract_months": 36
        }
    )

    assert response.status_code == 422
