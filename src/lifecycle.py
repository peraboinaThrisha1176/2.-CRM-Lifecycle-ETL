
import pandas as pd
import os

OUTPUT_PATH = "output"

# Load cleaned datasets
leads = pd.read_csv(
    os.path.join(OUTPUT_PATH, "clean_leads.csv")
)

activities = pd.read_csv(
    os.path.join(OUTPUT_PATH, "clean_activities.csv")
)

opportunities = pd.read_csv(
    os.path.join(OUTPUT_PATH, "clean_opportunities.csv")
)

orders = pd.read_csv(
    os.path.join(OUTPUT_PATH, "clean_orders.csv")
)

tickets = pd.read_csv(
    os.path.join(OUTPUT_PATH, "clean_tickets.csv")
)

# Load lead scores
scores = pd.read_csv(
    os.path.join(OUTPUT_PATH, "lead_scores.csv")
)

# Add score to every clean lead
leads = leads.merge(
    scores,
    on="lead_id",
    how="left"
)

leads["lead_score"] = leads["lead_score"].fillna(0)

# Calculate activity count
activity_counts = (
    activities.groupby("lead_id")
    .size()
    .reset_index(name="activity_count")
)

leads = leads.merge(
    activity_counts,
    on="lead_id",
    how="left"
)

leads["activity_count"] = leads["activity_count"].fillna(0)

# Identify leads with opportunities and orders
opportunity_ids = set(opportunities["lead_id"].dropna())
customer_ids = set(orders["lead_id"].dropna())

# Identify leads with open high-severity tickets
high_ticket_ids = set(
    tickets[
        (tickets["severity"] == "High") &
        (tickets["status"] != "Closed")
    ]["lead_id"].dropna()
)

def classify_lead(row, customer_ids, opportunity_ids, high_ticket_ids):

    lead_id = row["lead_id"]
    score = row["lead_score"]
    status = str(row["lead_status"]).strip().lower()

    if lead_id in customer_ids:
        if lead_id in high_ticket_ids:
            return (
                "At Risk",
                "Service",
                "High",
                "Existing customer has an open high-severity ticket"
            )
        else:
            return (
                "Customer",
                "Customer Success (Onboarding)",
                "Medium",
                "Lead has at least one order"
            )

    elif lead_id in opportunity_ids:
        return (
            "Opportunity",
            "Enterprise Sales",
            "High",
            "Lead has an active or recorded sales opportunity"
        )

    elif status in ["lost", "disqualified"]:
        return (
            "Lost",
            "Win-back",
            "Low",
            "Lead status is lost or disqualified"
        )

    elif score >= 15:
        return (
            "Sales Qualified",
            "Inside Sales",
            "High",
            "High engagement score indicates sales readiness"
        )

    elif score >= 5:
        return (
            "Engaged",
            "Marketing Nurture",
            "Medium",
            "Lead has moderate activity engagement"
        )

    else:
        return (
            "New Lead",
            "Marketing Nurture",
            "Low",
            "Lead has low or no recorded engagement"
        )


# Apply lifecycle classification
results = leads.apply(
    lambda row: classify_lead(
        row,
        customer_ids,
        opportunity_ids,
        high_ticket_ids
    ),
    axis=1
)

leads[["lifecycle_stage", "assigned_team", "priority", "reason"]] = pd.DataFrame(
    results.tolist(),
    index=leads.index
)

# Save lifecycle output
leads.to_csv(
    os.path.join(OUTPUT_PATH, "lifecycle_leads.csv"),
    index=False
)

print("Lifecycle classification completed!")

print("\nLifecycle stage counts:")
print(leads["lifecycle_stage"].value_counts())

print("\nTeam workload:")
print(leads["assigned_team"].value_counts())

print("\nTotal leads classified:", len(leads))