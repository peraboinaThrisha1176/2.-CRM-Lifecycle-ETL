
import pandas as pd
import os

DATA_PATH = "data/raw"
OUTPUT_PATH = "output"

os.makedirs(OUTPUT_PATH, exist_ok=True)

AS_OF_DATE = pd.Timestamp("2026-11-16")


def clean_tickets(df):
    df = df.copy()

    # Standardize text columns
    for col in ["ticket_id", "lead_id", "status", "severity"]:
        df[col] = df[col].astype("string").str.strip()

    df["status"] = df["status"].str.title()
    df["severity"] = df["severity"].str.title()

    # Convert opened date
    df["opened_date"] = pd.to_datetime(
        df["opened_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    valid_statuses = ["Open", "Pending", "Escalated", "Closed"]
    valid_severities = ["Low", "Medium", "High"]

    reasons = []

    for _, row in df.iterrows():
        reason = []

        if pd.isna(row["ticket_id"]) or not row["ticket_id"]:
            reason.append("Missing ticket ID")

        if pd.isna(row["lead_id"]) or not row["lead_id"]:
            reason.append("Missing lead ID")

        if row["status"] not in valid_statuses:
            reason.append("Invalid ticket status")

        if row["severity"] not in valid_severities:
            reason.append("Invalid ticket severity")

        if pd.isna(row["opened_date"]):
            reason.append("Invalid opened date")
        elif row["opened_date"] > AS_OF_DATE:
            reason.append("Future opened date")

        reasons.append("; ".join(reason))

    df["reason"] = reasons

    rejected = df[df["reason"] != ""].copy()
    valid = df[df["reason"] == ""].copy()

    # Remove duplicate ticket IDs
    duplicate_mask = valid.duplicated(
        subset=["ticket_id"], keep="first"
    )

    duplicates = valid[duplicate_mask].copy()
    duplicates["reason"] = "Duplicate ticket ID"

    rejected = pd.concat(
        [rejected, duplicates],
        ignore_index=True
    )

    clean = valid[~duplicate_mask].copy()
    clean = clean.drop(columns=["reason"])

    clean.to_csv(
        os.path.join(OUTPUT_PATH, "clean_tickets.csv"),
        index=False
    )

    rejected.to_csv(
        os.path.join(OUTPUT_PATH, "rejected_tickets.csv"),
        index=False
    )

    return clean, rejected


if __name__ == "__main__":

    tickets = pd.read_csv(
        os.path.join(DATA_PATH, "tickets.csv")
    )

    clean_tickets_df, rejected_tickets = clean_tickets(tickets)

    print("Original tickets:", len(tickets))
    print("Clean tickets:", len(clean_tickets_df))
    print("Rejected tickets:", len(rejected_tickets))

    print("\nRejection reasons:")
    if len(rejected_tickets) > 0:
        print(rejected_tickets["reason"].value_counts())
    else:
        print("No rejected records")

    print("\nTicket cleaning completed!")