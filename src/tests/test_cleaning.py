import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from clean_tickets import clean_tickets


def sample_tickets():
    return pd.DataFrame([
        {
            "ticket_id": "T001",
            "lead_id": "L001",
            "status": "open",
            "severity": "high",
            "opened_date": "2026-10-10"
        },
        {
            "ticket_id": "T002",
            "lead_id": "L002",
            "status": "closed",
            "severity": "low",
            "opened_date": "2026-10-12"
        },
        {
            "ticket_id": "T003",
            "lead_id": "L003",
            "status": "open",
            "severity": "high",
            "opened_date": "2026-12-01"
        }
    ])


def test_valid_tickets_are_cleaned():
    clean, rejected = clean_tickets(sample_tickets())

    assert len(clean) == 2
    assert len(rejected) == 1


def test_status_and_severity_are_standardized():
    clean, rejected = clean_tickets(sample_tickets())

    assert clean.iloc[0]["status"] == "Open"
    assert clean.iloc[0]["severity"] == "High"


def test_future_ticket_is_rejected():
    clean, rejected = clean_tickets(sample_tickets())

    assert "Future opened date" in rejected.iloc[0]["reason"]


def test_duplicate_ticket_id_is_rejected():
    df = sample_tickets()

    duplicate = df.iloc[[0]].copy()
    df = pd.concat([df, duplicate], ignore_index=True)

    clean, rejected = clean_tickets(df)

    assert clean["ticket_id"].nunique() == len(clean)
    assert "Duplicate ticket ID" in rejected["reason"].values