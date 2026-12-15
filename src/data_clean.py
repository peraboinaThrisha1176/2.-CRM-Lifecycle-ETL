import pandas as pd
import os

DATA_PATH = "data/raw"
OUTPUT_PATH = "output"

AS_OF_DATE = pd.Timestamp("2026-11-16")

os.makedirs(OUTPUT_PATH, exist_ok=True)


def clean_leads(df):
    df = df.copy()

    # Remove extra spaces
    for col in df.select_dtypes(include=["object", "string"]).columns:
        df[col] = df[col].astype("string").str.strip()

    # Standardize email
    df["email"] = df["email"].str.lower()

    # Validate email
    valid_email = df["email"].str.match(
        r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
        na=False
    )

    reasons = []

    for index, row in df.iterrows():
        reason = []

        if pd.isna(row["email"]) or row["email"] == "":
            reason.append("Missing email")
        elif not valid_email.loc[index]:
            reason.append("Invalid email format")

        reasons.append("; ".join(reason))

    df["reason"] = reasons

    rejected = df[df["reason"] != ""].copy()
    clean = df[df["reason"] == ""].copy()

    clean = clean.drop(columns=["reason"])

    return clean, rejected

def clean_activities(df):
    df = df.copy()

    for col in ["activity_id", "lead_id", "activity_type"]:
        df[col] = df[col].astype("string").str.strip()

    df["activity_type"] = df["activity_type"].str.lower()

    df["activity_date"] = pd.to_datetime(
        df["activity_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    reasons = []

    for _, row in df.iterrows():
        reason = []

        if pd.isna(row["activity_id"]) or not row["activity_id"]:
            reason.append("Missing activity ID")

        if pd.isna(row["lead_id"]) or not row["lead_id"]:
            reason.append("Missing lead ID")

        if pd.isna(row["activity_date"]):
            reason.append("Invalid activity date")
        elif row["activity_date"] > AS_OF_DATE:
            reason.append("Future activity date")

        reasons.append("; ".join(reason))

    df["reason"] = reasons

    rejected = df[df["reason"] != ""].copy()
    valid = df[df["reason"] == ""].copy()

    duplicate_mask = valid.duplicated(
        subset=["activity_id"],
        keep="first"
    )

    duplicates = valid[duplicate_mask].copy()
    duplicates["reason"] = "Duplicate activity ID"

    rejected = pd.concat(
        [rejected, duplicates],
        ignore_index=True
    )

    clean = valid[~duplicate_mask].copy()
    clean = clean.drop(columns=["reason"])

    return clean, rejected

def clean_opportunities(df):
    df = df.copy()

    for col in ["opp_id", "lead_id", "stage"]:
        df[col] = df[col].astype("string").str.strip()

    df["stage"] = df["stage"].str.title()

    df["amount"] = (
        df["amount"].astype("string")
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
    )

    df["amount"] = pd.to_numeric(
        df["amount"], errors="coerce"
    )

    df["close_date"] = pd.to_datetime(
        df["close_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    reasons = []

    for _, row in df.iterrows():
        reason = []

        if pd.isna(row["opp_id"]) or not row["opp_id"]:
            reason.append("Missing opportunity ID")

        if pd.isna(row["lead_id"]) or not row["lead_id"]:
            reason.append("Missing lead ID")

        if pd.isna(row["amount"]) or row["amount"] < 0:
            reason.append("Invalid opportunity amount")

        if pd.isna(row["close_date"]):
            reason.append("Invalid close date")
        elif row["close_date"] > AS_OF_DATE:
            reason.append("Future close date")

        reasons.append("; ".join(reason))

    df["reason"] = reasons

    rejected = df[df["reason"] != ""].copy()
    valid = df[df["reason"] == ""].copy()

    duplicate_mask = valid.duplicated(
        subset=["opp_id"], keep="first"
    )

    duplicates = valid[duplicate_mask].copy()
    duplicates["reason"] = "Duplicate opportunity ID"

    rejected = pd.concat(
        [rejected, duplicates], ignore_index=True
    )

    clean = valid[~duplicate_mask].copy()
    clean = clean.drop(columns=["reason"])

    return clean, rejected


def clean_orders(df):
    df = df.copy()

    for col in ["order_id", "lead_id"]:
        df[col] = df[col].astype("string").str.strip()

    for col in ["amount"]:
        df[col] = (
            df[col].astype("string")
            .str.replace("$", "", regex=False)
            .str.replace(",", "", regex=False)
        )

        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    for col in ["order_date", "contract_end_date"]:
        df[col] = pd.to_datetime(
            df[col],
            format="mixed",
            dayfirst=True,
            errors="coerce"
        )

    reasons = []

    for _, row in df.iterrows():
        reason = []

        if pd.isna(row["order_id"]) or not row["order_id"]:
            reason.append("Missing order ID")

        if pd.isna(row["lead_id"]) or not row["lead_id"]:
            reason.append("Missing lead ID")

        if pd.isna(row["amount"]) or row["amount"] < 0:
            reason.append("Invalid order amount")

        if pd.isna(row["order_date"]):
            reason.append("Invalid order date")
        elif row["order_date"] > AS_OF_DATE:
            reason.append("Future order date")

        if pd.isna(row["contract_end_date"]):
            reason.append("Invalid contract end date")

        reasons.append("; ".join(reason))

    df["reason"] = reasons

    rejected = df[df["reason"] != ""].copy()
    valid = df[df["reason"] == ""].copy()

    duplicate_mask = valid.duplicated(
        subset=["order_id"], keep="first"
    )

    duplicates = valid[duplicate_mask].copy()
    duplicates["reason"] = "Duplicate order ID"

    rejected = pd.concat(
        [rejected, duplicates], ignore_index=True
    )

    clean = valid[~duplicate_mask].copy()
    clean = clean.drop(columns=["reason"])

    return clean, rejected

def clean_tickets(df):
    from clean_tickets import clean_tickets as ticket_cleaner
    return ticket_cleaner(df)