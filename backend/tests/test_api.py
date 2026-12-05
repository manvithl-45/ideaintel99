"""Automated tests for IDEAINTEL backend endpoints and the 3 core test cases."""

import asyncio
import httpx

from app.database import init_db
from app.main import app

init_db()


async def _request(method: str, path: str, json_body=None):
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://testserver"
    ) as client:
        return await client.request(method, path, json=json_body)


def test_health_endpoint():
    resp = asyncio.run(_request("GET", "/health"))
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert "mode" in data


def test_case_1_healthcare_medical_records():
    payload = {
        "idea_name": "MedBridge Exchange",
        "idea_description": "An online platform that allows hospitals to share patient medical records securely.",
        "domain": "Healthcare",
        "location": "India",
        "development_scale": "Minimum Viable Product (MVP)",
    }
    resp = asyncio.run(_request("POST", "/analyze", payload))
    assert resp.status_code == 200
    data = resp.json()
    assert data["overview"]["domain"] == "Healthcare"
    assert len(data["existing_implementations"]["implementations"]) >= 1
    assert data["capital_estimation"]["currency"] == "INR"
    assert data["capital_estimation"]["total_initial_capital_expected"] > 0
    assert len(data["improvement_opportunities"]["opportunities"]) >= 5
    assert len(data["implementation_roadmap"]["phases"]) == 6


def test_case_2_sustainability_smart_waste():
    payload = {
        "idea_description": "An IoT-based smart waste collection system that detects garbage-bin fill levels and optimizes collection routes.",
        "domain": "Sustainability",
        "location": "Global",
        "development_scale": "Startup / Commercial Product",
    }
    resp = asyncio.run(_request("POST", "/analyze", payload))
    assert resp.status_code == 200
    data = resp.json()
    assert data["capital_estimation"]["currency"] == "USD"
    assert len(data["existing_implementations"]["implementations"]) >= 1
    assert len(data["risk_analysis"]["risks"]) >= 1
    assert len(data["sources"]) >= 1


def test_case_3_connectivity_offline_disaster():
    payload = {
        "idea_description": "An offline communication network that allows people to exchange messages during natural disasters when internet connectivity is unavailable.",
        "domain": "Connectivity",
        "location": "India",
        "development_scale": "Minimum Viable Product (MVP)",
    }
    resp = asyncio.run(_request("POST", "/analyze", payload))
    assert resp.status_code == 200
    data = resp.json()
    assert data["capital_estimation"]["currency"] == "INR"
    assert len(data["existing_implementations"]["implementations"]) >= 1
    assert data["final_recommendation"]["worth_exploring"]


def test_estimate_cost_endpoint():
    payload = {
        "idea_description": "A B2B SaaS platform for farm inventory management.",
        "domain": "Agriculture",
        "location": "India",
        "development_scale": "Minimum Viable Product (MVP)",
        "team_size": 3,
        "requires_hardware_iot": False,
        "requires_ai_apis": False,
        "requires_regulatory_compliance": False,
    }
    resp = asyncio.run(_request("POST", "/estimate-cost", payload))
    assert resp.status_code == 200
    data = resp.json()
    assert data["currency"] == "INR"
    assert (
        data["total_initial_capital_minimum"]
        <= data["total_initial_capital_expected"]
        <= data["total_initial_capital_higher"]
    )


def test_evolve_idea_endpoint():
    payload = {
        "original_idea_description": "A centralized medical record platform for hospitals.",
        "modified_idea_description": "An offline-first medical record platform for rural healthcare clinics.",
        "domain": "Healthcare",
        "location": "India",
        "development_scale": "Minimum Viable Product (MVP)",
    }
    resp = asyncio.run(_request("POST", "/evolve", payload))
    assert resp.status_code == 200
    data = resp.json()
    assert len(data["key_changes_identified"]) >= 1
    assert "updated_report" in data


def test_history_and_validation_error():
    bad_resp = asyncio.run(_request("POST", "/analyze", {"idea_description": "short"}))
    assert bad_resp.status_code == 422

    hist_resp = asyncio.run(_request("GET", "/history"))
    assert hist_resp.status_code == 200
    assert isinstance(hist_resp.json(), list)
