import json
import pandas as pd
from datetime import datetime
import re

WEB_LOG_PATTERN = re.compile(
    r'(?P<ip>\d+\.\d+\.\d+\.\d+).*?"(?:GET|POST).*?"\s(?P<status>\d{3})'
)

def parse_windows(path):
    with open(path) as f:
        data = json.load(f)
    df = pd.DataFrame(data)
    df["source"] = "windows"
    return df

def parse_linux(path):
    records = []
    with open(path) as f:
        for line in f:
            if "Failed password" in line:
                ip = line.split()[-1]
                records.append({
                    "timestamp": datetime.now(),
                    "event_id": 1001,
                    "username": "root",
                    "ip": ip,
                    "message": line.strip(),
                    "source": "linux"
                })
            elif "Accepted password" in line:
                ip = line.split()[-1]
                records.append({
                    "timestamp": datetime.now(),
                    "event_id": 1002,
                    "username": "root",
                    "ip": ip,
                    "message": "Successful SSH login",
                    "source": "linux"
                })
    return pd.DataFrame(records)

def parse_web(path):
    records = []
    with open(path) as f:
        for line in f:
            match = WEB_LOG_PATTERN.search(line)
            if not match:
                continue  # skip malformed lines safely

            ip = match.group("ip")
            status = int(match.group("status"))

            event_id = 2001 if status in [401, 403] else 2002

            records.append({
                "timestamp": datetime.now(),
                "event_id": event_id,
                "username": "web-user",
                "ip": ip,
                "message": line.strip(),
                "source": "web"
            })
    return pd.DataFrame(records)

def normalize(dfs):
    df = pd.concat(dfs, ignore_index=True)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df
