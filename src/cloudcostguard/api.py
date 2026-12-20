"""FastAPI service. Run: uvicorn cloudcostguard.api:app --reload"""
from typing import List

import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

from .data_gen import generate_daily_costs, generate_instances
from .detect import detect_anomalies, evaluate
from .rightsize import recommend

app = FastAPI(title="CloudCostGuard", version="0.1.0")


class CostRecord(BaseModel):
    date: str
    service: str
    cost: float


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/demo/anomalies")
def demo_anomalies():
    """Run detection on synthetic data and report quality metrics."""
    flagged = detect_anomalies(generate_daily_costs())
    hits = flagged[flagged["is_anomaly"]][["date", "service", "cost", "z_score"]]
    hits = hits.assign(date=hits["date"].dt.strftime("%Y-%m-%d")).round(2)
    return {"metrics": evaluate(flagged), "anomalies": hits.to_dict("records")}


@app.post("/anomalies")
def anomalies(records: List[CostRecord]):
    """Detect anomalies in your own daily cost records."""
    df = pd.DataFrame([r.model_dump() for r in records])
    df["date"] = pd.to_datetime(df["date"])
    flagged = detect_anomalies(df)
    hits = flagged[flagged["is_anomaly"]][["date", "service", "cost", "z_score"]]
    hits = hits.assign(date=hits["date"].dt.strftime("%Y-%m-%d")).round(2)
    return {"anomalies": hits.to_dict("records")}


@app.get("/demo/rightsizing")
def demo_rightsizing():
    rec = recommend(generate_instances())
    return {
        "total_monthly_saving": float(rec["monthly_saving"].sum().round(2)),
        "downsize_count": int((rec["action"] == "downsize").sum()),
        "recommendations": rec[rec["action"] == "downsize"].to_dict("records"),
    }
