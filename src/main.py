
import pandas as pd
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


from deduplicate_leads import deduplicate_leads

from data_clean import (
    clean_leads,
    clean_activities,
    clean_opportunities,
    clean_orders,
    clean_tickets
)

DATA_PATH = "data/raw"
OUTPUT_PATH = "output"

os.makedirs(OUTPUT_PATH, exist_ok=True)


def run_cleaning():

    datasets = {
        "leads": clean_leads,
        "activities": clean_activities,
        "opportunities": clean_opportunities,
        "orders": clean_orders,
        "tickets": clean_tickets
    }

    for name, cleaning_function in datasets.items():

        raw_file = os.path.join(DATA_PATH, f"{name}.csv")
        df = pd.read_csv(raw_file)

        clean_df, rejected_df = cleaning_function(df)

        clean_df.to_csv(
            os.path.join(OUTPUT_PATH, f"clean_{name}.csv"),
            index=False
        )

        rejected_df.to_csv(
            os.path.join(OUTPUT_PATH, f"rejected_{name}.csv"),
            index=False
        )

        print(f"\n{name.upper()}")
        print("Original:", len(df))
        print("Clean:", len(clean_df))
        print("Rejected:", len(rejected_df))


def main():

    print("\n--- DATA CLEANING ---")
    run_cleaning()

    print("\n--- LEAD DEDUPLICATION ---")

    leads = pd.read_csv(
        os.path.join(OUTPUT_PATH, "clean_leads.csv")
    )

    clean, duplicate_rejected, mapping, id_mapping = deduplicate_leads(leads)

    clean.to_csv(
        os.path.join(OUTPUT_PATH, "clean_leads.csv"),
        index=False
    )

    duplicate_rejected.to_csv(
        os.path.join(OUTPUT_PATH, "duplicate_leads.csv"),
        index=False
    )

    mapping.to_csv(
        os.path.join(OUTPUT_PATH, "lead_id_mapping.csv"),
        index=False
    )

    print("Original cleaned leads:", len(leads))
    print("Deduplicated leads:", len(clean))
    print("Duplicate leads:", len(duplicate_rejected))
    print("Lead ID mappings:", len(mapping))

   
    print("\n--- UPDATING RELATED LEAD IDs ---")

    related_files = [
        "clean_activities.csv",
        "clean_opportunities.csv",
        "clean_orders.csv",
        "clean_tickets.csv"
    ]

    for filename in related_files:
        file_path = os.path.join(OUTPUT_PATH, filename)
        df = pd.read_csv(file_path)

        df["lead_id"] = df["lead_id"].replace(id_mapping)

        df.to_csv(file_path, index=False)

        print(f"{filename}: Lead IDs updated successfully")

    print("\n--- LEAD SCORING ---")
    import lead_scoring

    print("\n--- LIFECYCLE CLASSIFICATION ---")
    import lifecycle

    print("\n--- DATABASE LOADING ---")
    import database

    print("\nETL pipeline completed!")



if __name__ == "__main__":
    main()
