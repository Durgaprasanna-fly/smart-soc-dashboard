def correlate(df, minutes):
    df = df.sort_values("timestamp")
    df["delta"] = df.groupby("ip")["timestamp"].diff().dt.seconds.fillna(0)
    return df[df["delta"] <= minutes * 60]
