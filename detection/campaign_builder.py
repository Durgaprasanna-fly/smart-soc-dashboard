def build_campaigns(df):
    return df.groupby(
        ["ip", "mitre_id"]
    ).agg(
        total_risk=("risk_score", "sum"),
        events=("event_id", "count")
    ).reset_index()
