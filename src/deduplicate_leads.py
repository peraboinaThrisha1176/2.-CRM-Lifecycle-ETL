
import pandas as pd


def deduplicate_leads(leads):

    leads = leads.copy()

    leads["email_clean"] = (
        leads["email"].astype("string").str.strip().str.lower()
    )

    leads["created_date_parsed"] = pd.to_datetime(
        leads["created_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    valid_email = (
        leads["email_clean"].notna()
        & leads["email_clean"].ne("")
    )

    leads_with_email = leads[valid_email].copy()
    leads_without_email = leads[~valid_email].copy()

    leads_with_email = leads_with_email.sort_values(
        ["created_date_parsed", "lead_id"],
        na_position="last"
    )

    duplicate_rows = leads_with_email[
        leads_with_email.duplicated(
            subset=["email_clean"], keep="first"
        )
    ].copy()

    primary_rows = leads_with_email.drop_duplicates(
        subset=["email_clean"], keep="first"
    ).copy()

    primary_map = primary_rows.set_index(
        "email_clean"
    )["lead_id"].to_dict()

    mapping = duplicate_rows[["lead_id", "email_clean"]].copy()

    mapping["primary_lead_id"] = mapping["email_clean"].map(
        primary_map
    )

    mapping = mapping.rename(
        columns={"lead_id": "duplicate_lead_id"}
    )

    duplicate_rejected = duplicate_rows.drop(
        columns=["email_clean", "created_date_parsed"]
    ).copy()

    duplicate_rejected["reason"] = (
        "Duplicate email; merged into primary lead"
    )

    clean = pd.concat(
        [primary_rows, leads_without_email],
        ignore_index=True
    )

    clean = clean.drop(
        columns=["email_clean", "created_date_parsed"]
    )

    id_mapping = dict(zip(
        mapping["duplicate_lead_id"],
        mapping["primary_lead_id"]
    ))

    return clean, duplicate_rejected, mapping, id_mapping
