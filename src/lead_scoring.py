
import pandas as pd
import os

OUTPUT_PATH = "output"

# Activity scoring weights
activity_scores = {
    "web_visit": 1,
    "email_open": 2,
    "form_submit": 5,
    "call": 4,
    "meeting": 6,
    "demo_request": 8
}

# Load cleaned activities
activities = pd.read_csv(
    os.path.join(OUTPUT_PATH, "clean_activities.csv")
)

# Assign points to activities
activities["score"] = activities["activity_type"].map(
    activity_scores
)

# Calculate total score for each lead
lead_scores = (
    activities.groupby("lead_id")["score"]
    .sum()
    .reset_index()
)

lead_scores.rename(
    columns={"score": "lead_score"},
    inplace=True
)

# Save lead scores
lead_scores.to_csv(
    os.path.join(OUTPUT_PATH, "lead_scores.csv"),
    index=False
)

print("Lead scoring completed!")
print("Total leads scored:", len(lead_scores))

print("\nTop 10 leads:")
print(
    lead_scores.sort_values(
        by="lead_score",
        ascending=False
    ).head(10)
)
