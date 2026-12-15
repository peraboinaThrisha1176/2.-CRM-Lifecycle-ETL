import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lifecycle import classify_lead


def test_at_risk_customer():
    row = {
        "lead_id": "L001",
        "lead_score": 2,
        "lead_status": "new"
    }

    result = classify_lead(
        row, {"L001"}, set(), {"L001"}
    )

    assert result[0] == "At Risk"
    assert result[1] == "Service"
    assert result[2] == "High"


def test_customer():
    row = {
        "lead_id": "L002",
        "lead_score": 5,
        "lead_status": "new"
    }

    result = classify_lead(
        row, {"L002"}, set(), set()
    )

    assert result[0] == "Customer"


def test_opportunity():
    row = {
        "lead_id": "L003",
        "lead_score": 2,
        "lead_status": "new"
    }

    result = classify_lead(
        row, set(), {"L003"}, set()
    )

    assert result[0] == "Opportunity"


def test_lost_lead():
    row = {
        "lead_id": "L004",
        "lead_score": 2,
        "lead_status": "lost"
    }

    result = classify_lead(
        row, set(), set(), set()
    )

    assert result[0] == "Lost"


def test_sales_qualified():
    row = {
        "lead_id": "L005",
        "lead_score": 15,
        "lead_status": "new"
    }

    result = classify_lead(
        row, set(), set(), set()
    )

    assert result[0] == "Sales Qualified"


def test_engaged():
    row = {
        "lead_id": "L006",
        "lead_score": 5,
        "lead_status": "new"
    }

    result = classify_lead(
        row, set(), set(), set()
    )

    assert result[0] == "Engaged"


def test_new_lead():
    row = {
        "lead_id": "L007",
        "lead_score": 0,
        "lead_status": "new"
    }

    result = classify_lead(
        row, set(), set(), set()
    )

    assert result[0] == "New Lead"