from fastapi.testclient import TestClient

from cloudcostguard.api import app
from cloudcostguard.data_gen import generate_daily_costs, generate_instances
from cloudcostguard.detect import detect_anomalies, evaluate
from cloudcostguard.rightsize import recommend


def test_detection_quality():
    m = evaluate(detect_anomalies(generate_daily_costs()))
    assert m["recall"] >= 0.5       # catches most injected spikes
    assert m["precision"] >= 0.5    # not too many false alarms


def test_rightsizing_savings_non_negative():
    rec = recommend(generate_instances())
    assert (rec["monthly_saving"] >= 0).all()
    assert (rec["recommended_vcpu"] <= rec["vcpu"]).all()


def test_api_endpoints():
    c = TestClient(app)
    assert c.get("/health").json() == {"status": "ok"}
    assert "metrics" in c.get("/demo/anomalies").json()
    assert "total_monthly_saving" in c.get("/demo/rightsizing").json()
