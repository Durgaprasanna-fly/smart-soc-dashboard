def detect_bruteforce(df, threshold):
    failed = df[df["event_id"].isin([4625, 1001])]
    grouped = failed.groupby("ip").size().reset_index(name="count")
    alerts = grouped[grouped["count"] >= threshold]
    alerts["alert_type"] = "Brute Force"
    return alerts
