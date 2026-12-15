
import pandas as pd
import os

OUTPUT_PATH = "output"
QUEUE_PATH = os.path.join(OUTPUT_PATH, "team_queues")

os.makedirs(QUEUE_PATH, exist_ok=True)

# Load lifecycle leads
leads = pd.read_csv(
    os.path.join(OUTPUT_PATH, "lifecycle_leads.csv")
)

# Sort by priority
priority_order = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

leads["priority_order"] = leads["priority"].map(priority_order)

leads = leads.sort_values(
    by=["priority_order", "lead_score"],
    ascending=[True, False]
)

# Generate one CSV for each team
teams = leads["assigned_team"].dropna().unique()

for team in teams:

    team_data = leads[
        leads["assigned_team"] == team
    ].copy()

    # Remove helper column
    team_data = team_data.drop(
        columns=["priority_order"]
    )

    # Create filename
    filename = (
        team.lower()
        .replace(" ", "_")
        .replace("(", "")
        .replace(")", "")
    )

    output_file = os.path.join(
        QUEUE_PATH,
        filename + "_queue.csv"
    )

    team_data.to_csv(
        output_file,
        index=False
    )

    print(
        f"{team}: {len(team_data)} leads saved"
    )

print("\nTeam work queues created successfully!")
