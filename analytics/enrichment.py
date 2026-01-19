import yaml

def enrich_mitre(df):
    with open("mitre/technique_mapping.yaml", "r") as f:
        mitre = yaml.safe_load(f)

    # Initialize columns
    df["mitre_id"] = None
    df["mitre_name"] = None
    df["severity"] = "Low"
    df["confidence"] = 0.5

    for tid, data in mitre.items():
        # SAFETY CHECK (this fixes your error)
        events = data.get("events", [])

        if not events:
            continue  # skip techniques without event mapping

        mask = df["event_id"].isin(events)

        df.loc[mask, "mitre_id"] = tid
        df.loc[mask, "mitre_name"] = data.get("name", "Unknown")
        df.loc[mask, "severity"] = data.get("severity", "Low")
        df.loc[mask, "confidence"] = data.get("confidence", 0.5)

    return df
