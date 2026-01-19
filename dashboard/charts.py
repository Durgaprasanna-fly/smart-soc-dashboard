import plotly.express as px
import pandas as pd

def mitre_risk(df: pd.DataFrame):
    """
    Clean SOC-style visualization of aggregated risk by MITRE technique.
    """

    df = df.copy()

    # Safety checks
    df["mitre_id"] = df.get("mitre_id", "UNMAPPED").fillna("UNMAPPED")
    df["risk_score"] = pd.to_numeric(df.get("risk_score", 0), errors="coerce").fillna(0)
    df["source"] = df.get("source", "Unknown").fillna("Unknown")

    grouped = (
        df.groupby(["mitre_id", "source"], as_index=False)
          .agg(total_risk=("risk_score", "sum"))
          .sort_values("total_risk", ascending=False)
    )

    fig = px.bar(
        grouped,
        x="mitre_id",
        y="total_risk",
        color="source",
        text="total_risk",
        title="Aggregated Risk Score by MITRE ATT&CK Technique",
        labels={
            "mitre_id": "MITRE Technique",
            "total_risk": "Total Risk Score",
            "source": "Log Source"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.1f}",
        textposition="outside"
    )

    fig.update_layout(
        height=500,
        xaxis_tickangle=-40,
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis_gridcolor="rgba(200,200,200,0.3)",
        title_font_size=20
    )

    return fig
