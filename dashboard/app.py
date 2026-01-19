import streamlit as st
import pandas as pd
import sqlite3
from charts import mitre_risk


# Page Configuration

st.set_page_config(
    page_title="Smart SOC Analytics Dashboard",
    page_icon="🛡️",
    layout="wide"
)


# Header

st.markdown(
    """
    <h1 style="text-align:center;">🛡️ Smart SOC Analytics Dashboard</h1>
    <p style="text-align:center; color:gray;">
    Centralized threat visibility with MITRE ATT&CK mapping and risk scoring
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# Load Data Safely

try:
    conn = sqlite3.connect("storage/database.db")
    alerts = pd.read_sql("SELECT * FROM alerts", conn)
    conn.close()
except Exception as e:
    st.error(f"Database error: {e}")
    st.stop()

if alerts.empty:
    st.warning("No alerts found. Run main.py to generate data.")
    st.stop()


# Data Hygiene

alerts["risk_score"] = pd.to_numeric(alerts.get("risk_score", 0), errors="coerce").fillna(0)
alerts["severity"] = alerts.get("severity", "Unknown").fillna("Unknown")
alerts["mitre_id"] = alerts.get("mitre_id", "UNMAPPED").fillna("UNMAPPED")
alerts["source"] = alerts.get("source", "Unknown").fillna("Unknown")


# KPI CARDS

st.subheader("📊 SOC Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    label="Total Alerts",
    value=len(alerts)
)

high_risk = alerts[alerts["risk_score"] >= 70]
col2.metric(
    label="High Risk Alerts",
    value=len(high_risk),
    delta="Immediate Attention" if len(high_risk) > 0 else "Stable"
)

col3.metric(
    label="Unique Attacker IPs",
    value=alerts["ip"].nunique()
)

col4.metric(
    label="MITRE Techniques",
    value=alerts["mitre_id"].nunique()
)

st.divider()


# FILTERS

st.subheader("🔎 Analyst Filters")

fcol1, fcol2 = st.columns(2)

with fcol1:
    selected_severity = st.multiselect(
        "Severity",
        options=sorted(alerts["severity"].unique()),
        default=sorted(alerts["severity"].unique())
    )

with fcol2:
    selected_source = st.multiselect(
        "Log Source",
        options=sorted(alerts["source"].unique()),
        default=sorted(alerts["source"].unique())
    )

filtered_alerts = alerts[
    (alerts["severity"].isin(selected_severity)) &
    (alerts["source"].isin(selected_source))
]

st.divider()


# CHARTS

st.subheader("📈 Threat Risk by MITRE ATT&CK")

if filtered_alerts.empty:
    st.info("No alerts match the selected filters.")
else:
    fig = mitre_risk(filtered_alerts)
    st.plotly_chart(fig, use_container_width=True)

st.divider()


# ALERT TABLE

st.subheader("🧾 Alert Details")

st.dataframe(
    filtered_alerts.sort_values("risk_score", ascending=False),
    use_container_width=True,
    height=450
)

st.caption(
    "Tip: Focus first on High Risk alerts mapped to multiple MITRE techniques."
)
