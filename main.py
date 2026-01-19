from analytics.log_parser import parse_windows, parse_linux, parse_web, normalize
from analytics.enrichment import enrich_mitre
from analytics.correlation import correlate
from detection.risk_scoring import score
from storage.db_utils import save
import yaml

with open("config/settings.yaml") as f:
    cfg = yaml.safe_load(f)

windows = parse_windows("data/raw_logs/windows_events.json")
linux = parse_linux("data/raw_logs/linux_auth.log")
web = parse_web("data/raw_logs/web_access.log")

df = normalize([windows, linux, web])
df = enrich_mitre(df)
df = correlate(df, cfg["correlation"]["time_window_minutes"])

critical_ips = cfg.get("assets", {}).get("critical_ips", [])

df["risk_score"] = df.apply(
    lambda r: score(r, r["ip"] in critical_ips),
    axis=1
)

save(df, "alerts")
print("SOC pipeline executed with extended data")
