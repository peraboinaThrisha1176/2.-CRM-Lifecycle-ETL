
import pandas as pd
import os

OUTPUT_PATH = "output"

lead_file = os.path.join(OUTPUT_PATH, "clean_leads.csv")
valid_leads = set(
    pd.read_csv(lead_file)["lead_id"].astype(str)
)

files = [
    "activities",
    "opportunities",
    "orders",
    "tickets"
]

for name in files:
    clean_file = os.path.join(
        OUTPUT_PATH, f"clean_{name}.csv"
    )
    rejected_file = os.path.join(
        OUTPUT_PATH, f"rejected_{name}.csv"
    )

    df = pd.read_csv(clean_file)

    orphan_mask = ~df["lead_id"].astype(str).isin(valid_leads)

    orphan = df[orphan_mask].copy()
    clean = df[~orphan_mask].copy()

    if not orphan.empty:
        orphan["reason"] = "Unknown or rejected lead ID"

        if os.path.exists(rejected_file):
            old_rejected = pd.read_csv(rejected_file)
            rejected = pd.concat(
                [old_rejected, orphan],
                ignore_index=True
            )
        else:
            rejected = orphan

        rejected.to_csv(rejected_file, index=False)

    clean.to_csv(clean_file, index=False)

    print(
        f"{name}: {len(clean)} clean, "
        f"{len(orphan)} quarantined"
    )

print("\nOrphan record quarantine completed!")
